# HTTP
## HTTP 状态码

**（1）2XX 成功**

- 200 OK，表示从客户端发来的请求在服务器端被正确处理
- 204 No content，表示请求成功，但响应报文不含实体的主体部分
- 205 Reset Content，表示请求成功，但响应报文不含实体的主体部分，但是与 204 响应不同在于要求请求方重置内容
- 206 Partial Content，进行范围请求

**（2）3XX 重定向**

- 301 moved permanently，永久性重定向，表示资源已被分配了新的 URL
- 302 found，临时性重定向，表示资源临时被分配了新的 URL
- 303 see other，表示资源存在着另一个 URL，应使用 GET 方法获取资源
- 304 not modified，表示服务器允许访问资源，但因发生请求未满足条件的情况
- 307 temporary redirect，临时重定向，和302含义类似，但是期望客户端保持请求方法不变向新的地址发出请求

**（3）4XX 客户端错误**

- 400 bad request，请求报文存在语法错误
- 401 unauthorized，表示发送的请求需要有通过 HTTP 认证的认证信息
- 403 forbidden，表示对请求资源的访问被服务器拒绝
- 404 not found，表示在服务器上没有找到请求的资源

**（4）5XX 服务器错误**

- 500 internal sever error，表示服务器端在执行请求时发生了错误
- 501 Not Implemented，表示服务器不支持当前请求所需要的某个功能
- 503 service unavailable，表明服务器暂时处于超负载或正在停机维护，无法处理请求

---
## HTTP 方法

- **GET**：查资源；参数在 URL 查询串；幂等、可缓存；一般无请求体（如 `GET /v1/models`）。
- **POST**：提交/创建资源；数据放 body；不幂等（如 `POST /v1/chat/completions`）。
- **PUT**：整体替换资源，幂等；**PATCH**：局部更新，非幂等。
- **DELETE**：删除资源，幂等。
- **HEAD**：只要响应头，不要响应体；
- **OPTIONS**：查询支持的方法 / CORS 预检。
---
## HTTP 请求头与响应头

- **认证**：`Authorization: Bearer <API Key>`（OpenAI 兼容 API 最常见）；也有厂商用 `x-api-key` / `api-key`。
- **内容类型**：请求 `Content-Type: application/json`；响应 `Content-Type: application/json` 或 `text/event-stream`（流式）；`Accept` 表示客户端能接受的类型。
- **长度与编码**：`Content-Length` 固定长度；`Transfer-Encoding: chunked` 分块传输；`Content-Encoding: gzip` 压缩（流式被缓冲/压缩会影响实时性）。
- **链路追踪**：`X-Request-Id` / `x-request-id`（各家命名不同，也有 `traceparent`）；排障时拿它搜日志、串一次调用。
- **缓存/重试控制**：`Cache-Control`、`ETag` / `If-None-Match`（命中返回 304）；`Retry-After`（429/503 时告诉多久后重试）。
- **跨域（浏览器场景）**：`Origin`、`Access-Control-Allow-Origin`、`Access-Control-Allow-Headers`。
- 其他常见：`User-Agent`、`Accept-Encoding`、`Connection`。

---
# SSE 流式响应

## SSE 协议与数据格式

- SSE（Server-Sent Events）：建立在 HTTP 上的**服务端单向推送**；客户端发普通请求，服务端保持连接、边生成边写回。
- 响应头：`Content-Type: text/event-stream`、`Cache-Control: no-cache`、`Connection: keep-alive`。
- **事件格式**（一行一个字段）：`event:` 事件类型、`data:` 数据（可多行）、`id:` 事件 ID、`retry:` 重连毫秒数；**空行**表示一个事件结束。
- 以 `:` 开头的行是注释，常用来做心跳，如 `: ping`。
- **OpenAI 风格**：每条都是 `data: {json}`，最后 `data: [DONE]` 结束。
- 浏览器原生 `EventSource` 只能发 GET、不能自定义请求头；要带 `Authorization` 得用 `fetch` + `ReadableStream` 自己解析。

## 流式输出与结束标记

- 生成一个/一批 token 就发一个 chunk（一个 SSE 事件），客户端拿到就渲染，体验是“打字机”。
- OpenAI 风格 chunk：`{"id":"chatcmpl-…","object":"chat.completion.chunk","created":…,"model":"…","choices":[{"index":0,"delta":{"content":"你"},"finish_reason":null}]}`；`delta.content` 逐块拼接。
- 首个 chunk 的 `delta` 里可能有 `role:"assistant"`；之后是内容。
- **结束信号两重**：某块 `finish_reason` 变成 `stop`（正常）/ `length`（到 max_tokens）/ `tool_calls` / `content_filter`；随后 `data: [DONE]`。
- **流式里的 usage**：OpenAI 默认最后不返回 usage；加 `stream_options: {"include_usage": true}` 后，在 `[DONE]` 前多一个 `choices: []` 的 chunk 带 `usage`（流被中断可能收不到）。
- 兼容网关行为不一定一致：有的不发 `[DONE]`、有的把 usage 混在最后一个内容 chunk、有的不认 `stream_options`。

## 流式异常

- **中途断开**：没有 `finish_reason` 或 `[DONE]`，内容突然结束 → 被截断；常见于网络抖动、上游超时、LB/代理空闲超时（如 60s/100s）。
- **超时**：连接超时（建连慢）、首 token 超时（TTFT 太大，推理慢/排队）、读超时（流中间长时间无数据）——要分清卡在哪一步。
- **被缓冲**：客户端等半天，然后一次性收到全部 → 中间代理（Nginx/网关/CDN）开了 `proxy_buffering` 或 gzip 缓冲。
- **429 / 5xx**：429 是限流或额度（看 `Retry-After` 和错误体 code）；502/503/504 多是网关或上游超时/过载；上游报错有时包在流里的 `data: {"error":…}` 事件中。
- **重复/乱序**：重试导致重复、多个 choice、代理重发；正常 SSE 应按顺序到达。
- **解析失败**：chunk 是半个 JSON、把注释/心跳行当数据、事件粘连、`data:` 后多空格 → 按“行”读、按空行切事件、跳过非 `data:` 行再 parse。
- 排查顺序：状态码 → 错误体 code → 直连上游 vs 走网关对比 → 请求 ID + 日志 + 调用链路 → 上游渠道状态。

## 流式与非流式差异

- **非流式**（`stream:false`，默认）：全部生成完一次性返回；`choices[0].message.content` 是完整字符串；一定有 usage；实现简单。
- **流式**（`stream:true`）：SSE 增量返回；内容是多个 `delta.content` 拼起来的；首字快、总耗时体感好。
- 流式不自动带 usage（OpenAI 要 `include_usage`）；非流式每条都有。
- 出错表现不同：非流式通常直接 HTTP 错误码；流式可能先 200 再中途断流，或流里塞 error 事件。
- 业务取舍：聊天/长回答用流式；批处理/只要结果用非流式更省心。

---

# OpenAI 兼容 API

## 接口与请求格式

- 官方 `base_url` 是 `https://api.openai.com/v1`；核心接口 `POST /v1/chat/completions`（对话）、`GET /v1/models`、`POST /v1/embeddings`；OpenAI 现在新项目主推 `POST /v1/responses`，但“OpenAI 兼容”生态（含中转站）通常仍按 chat/completions 的形状。
- **请求头**：`Authorization: Bearer <API Key>`、`Content-Type: application/json`。
- **请求体**：`model`、`messages` 必填；常配 `temperature`、`top_p`、`max_tokens`/`max_completion_tokens`、`stream`、`stream_options`、`tools`、`tool_choice`、`response_format`。
- **“OpenAI 兼容”** = 端点路径、请求/响应 JSON 结构、鉴权方式、错误体格式尽量对齐 OpenAI；换 `base_url` + `api_key` 就能用 OpenAI SDK 接入。
- 兼容深度参差：看是否支持流式 SSE、`tool_calls`、多模态 `image_url`、`usage` 字段、`finish_reason`、错误码。
- curl 示例：`curl -N https://<base>/v1/chat/completions -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" -d '{"model":"gpt-4o-mini","messages":[{"role":"user","content":"hi"}],"stream":true}'`

## 消息结构与多轮对话

- `messages` 数组，每条 `{role, content}`；`role`：`system`（规则/人设）、`user`、`assistant`、`tool`（工具返回）。
- **模型无状态**：多轮对话是把历史消息按顺序整段传回（user→assistant→user…），模型不会记住上一轮。
- `system` 放最前，定角色和规则；多轮增长要注意上下文窗口，可裁剪/摘要/RAG。
- `content` 可以是字符串，也可以是多模态数组：`[{"type":"text","text":"…"},{"type":"image_url","image_url":{"url":"https://…"}}]`。
- 工具调用时：assistant 消息带 `tool_calls` → 客户端执行 → 把结果以 `{"role":"tool","tool_call_id":"call_…","content":"…"}` 发回。
- 上下文超长报 400（`context_length_exceeded`）；system 太长也会占 token。

## 常用请求参数

- `model`：模型 ID（如 `gpt-4o-mini`、`gpt-4o`、`deepseek-chat`）；兼容网关的模型名看平台文档。
- `temperature`：0~2，越高越随机，0 更稳定；`top_p`：核采样 0~1；两者一般只调一个。
- `max_tokens` / `max_completion_tokens`：输出上限（新模型用后者，`max_tokens` 已不推荐/部分模型不支持）。
- `stream` + `stream_options: {"include_usage": true}`：流式并拿 usage。
- `stop`：遇到指定字符串停；`n`：候选条数（兼容性不一）；`presence_penalty` / `frequency_penalty`：-2~2，减少重复。
- `tools` / `tool_choice` / `parallel_tool_calls`：工具定义、是否强制调用、是否允许并行。
- `response_format`：`{"type":"json_object"}` 或 JSON Schema 约束输出；`seed`：尽量可复现（不保证）；`logprobs`、`top_logprobs`：看概率。

## 响应结构与流式返回

- 非流式 `chat.completion`：`id`（本次请求唯一）、`object`、`created`、`model`、`choices[]`、`usage`、`system_fingerprint`。
- `choices[0]`：`index`、`message`（`role`、`content`，可能 `tool_calls` / `reasoning_content`）、`finish_reason`。
- `usage`：`prompt_tokens`、`completion_tokens`、`total_tokens`；可能带 `prompt_tokens_details.cached_tokens`、`completion_tokens_details.reasoning_tokens`。
- 流式 `chat.completion.chunk`：每块 `choices[0].delta`（`role`/`content`/`tool_calls`）+ `finish_reason`；`id` 各块相同；最后一个 usage chunk 可为空 choices。
- **错误**：非 2xx + `{"error":{"message","type","param","code"}}`。
- 响应 `id` / 响应头 request id 是排障线索：可让客户提供，用来搜日志。

## 兼容性与差异

- 兼容网关通常对齐“接口形状”，细节有差异：模型名单、参数支持范围、默认值、多返回字段。
- 常见差异：`max_tokens` vs `max_completion_tokens`；推理模型的 `reasoning_content`；`usage` 细项；流式是否带 usage / `[DONE]`。
- 多模态：`image_url` 传 URL 或 `data:image/jpeg;base64,...`；支持格式/大小/分辨率依上游而异。
- 工具调用：是否支持并行、流式下 `tool_calls` 的 delta 拼接（按 `index` 归并 `id`/`name`/`arguments`）。
- HTTP 状态码可能被网关改写（上游 429 变 500/503，鉴权 401/403），要结合 error code 和日志判断。
- 验证方法：同一请求打官方和兼容网关对比；看文档的“兼容性说明”；用最简 curl 复现。

---

# 大模型调用关键概念

## Token 与上下文窗口

- **Token**：模型处理文本的最小单位，不完全等于字词；中文大致 1 字 ≈ 1~2 token，英文约 0.75 词/token（依 tokenizer 不同）；计费、限流按 token。
- 输入 token（prompt）+ 输出 token（completion）= `total_tokens`；输出单价通常高于输入。
- **上下文窗口（context window）**：单次请求可容纳的 token 总上限（输入 + 输出）；超了报 400 `context_length_exceeded`。
- 各模型窗口不同（几 K 到上百万）；以该模型的文档为准。
- 上下文越长：越贵、越慢、中间信息越容易被忽略（lost in the middle）。
- 省上下文：裁历史 / 摘要 / 只带相关 RAG 片段 / 精简 system / 给输出留 max_tokens。

## 缓存

- **Prompt 缓存**：上游缓存重复的前缀（system、长文档、few-shot），命中的输入 token 更便宜/更快；OpenAI 自动，DeepSeek 用量里有 `prompt_cache_hit_tokens`；Anthropic 支持显式 `cache_control`。
- 命中条件：**前缀完全一致**、同一模型/账号/组织；前缀里放变化内容会打穿缓存。
- **语义缓存**：网关用向量相似度匹配历史问答直接返回（不一定每家都做）。
- 商家/网关还可能做结果去重缓存、渠道 key 缓存等。
- 账单里看 `cached_tokens` / 缓存命中量；缓存不保证 100% 命中，有 TTL。
- 排障：同样问题秒回且内容一模一样 → 可能命中缓存；不同 key / 不同模型不共享。

## 工具调用

- Function calling：请求带 `tools:[{type:"function",function:{name,description,parameters(JSON Schema)}}]`；模型返回 `tool_calls`（函数名 + arguments JSON），**不执行**。
- 客户端执行函数 → 结果以 `role:"tool"`（带 `tool_call_id`）放回 messages → 再请求模型 → 模型继续回答；可循环。
- `tool_choice`：`auto`（默认）/ `none` / 指定函数；`parallel_tool_calls` 控制并行调用多个工具。
- 流式：`delta.tool_calls` 按 `index` 拼（`id`、`function.name`、`function.arguments` 分段到达）。
- 排障：模型不调工具→看 description/Schema/`tool_choice`/温度；arguments JSON 不合法→看 schema 与模型；漏回 tool 结果 → 上下文不完整。
- **MCP** 是应用侧接工具的协议；function calling 是模型侧能力——两个层次。

## 多模态

- 多模态 = 文本、图片、音频、视频等一起输入或输出；OpenAI 兼容接口最常见是**视觉**（图片输入）和**语音**（转写/TTS）。
- 图片两种传法：公网 URL，或 base64 data URL `data:image/jpeg;base64,…`；`image_url.detail`（`auto`/`low`/`high`）控制分辨率/视觉 token 成本。
- 视觉 token 按图块计费，图越大/越清晰越贵。
- 音频：Whisper 转写、TTS；实时语音走 WebSocket/WebRTC。
- 文档/PDF：部分接口直接收 PDF 由模型解析，或先 OCR/文本抽取。
- 排障：图片 URL 404/需要鉴权、base64 缺前缀、格式/大小/分辨率不支持 → 400 或上游报错；流式输出仍是 text chunk。

## 配额与限流

- **配额/额度**：余额、可用 token/请求数、免费额度、渠道配额；用完直接拒（`insufficient_quota` 等）。
- **限流**：按 RPM（每分钟请求数）、TPM（每分钟 token 数）、RPD/TPD 等维度，按 key/账号/模型分别算。
- **429 两种含义**：`rate_limit_exceeded`（超速，等一等重试）vs `insufficient_quota`（额度/余额问题，重试没用，要充值）。
- 响应头常见 `x-ratelimit-limit-*`、`x-ratelimit-remaining-*`、`x-ratelimit-reset-*`、`retry-after`。
- 中转站还要受**上游渠道**的 TPM/并发限制：自己没超但通道超了也会 429/5xx。
- 处理：指数退避 + 抖动、尊重 `Retry-After`、降并发、切模型/渠道兜底、预估 token 提前限。
- **并发（concurrency）≠ 速率（rate）**；配额（钱/额度）≠ 限流（速度）。
---
# 调试与问题定位

## curl

## Postman

---
# 123

**1. 问上游渠道（最关键，优先问）**
> “我排障的时候要追上游限流和账单，想先了解渠道大概分几类。咱们国际站接 OpenAI、Claude，上游是走官方企业级 API 还是和聚合商、云市场合作？”

- 🔴 **红线回答**：号池、拼车、网页版转 API、逆向、自己养号、代理 IP 绕地区限制——涉及未授权接入、账号池、绕过厂商限制，违法风险高。
- ✅ 安全回答：官方企业合同、云厂商、有授权的分销，能说清渠道类型和限流策略。

**2. 问新渠道上线流程**
> “JD 提到参与新渠道上线验证，上线前技术上要验收哪些项？”

- 🔴 **红线回答**：“测通就上”“先接再说”，完全不提授权、支持地区、合规审批。
- ✅ 安全回答：要授权文件、支持地区清单、合规或法务过一遍。

**3. 问数据链路**
> “我平时排障看日志，国内站和国际站是分开两套后台看，还是同一套系统里一起看呀？”

- 🔴 **红线回答**：两边其实一个池、国内客户请求也走境外、日志随便导长期存、客户数据会被拿去做别的用途。
- ✅ 安全回答：链路由隔离、有脱敏、有留存规范、数据出境有告知和评估。

**4. 问你会被放到哪条线、干什么**
>  “我平时是只跟技术工单打交道，还是渠道和结算那边的事也得搭把手？”

- 🔴 **红线回答**：要你负责上游账号采购、换汇、代付、对接号池，或“两边都跟、什么都要干”。
- ✅ 安全回答：只管技术支持与排障，渠道和资金有专人负责；或明确只做国内站国产模型。

**5. 问模型路由与计费（顺带问）**
> “多模型兜底切换的时候，账单这块怎么跟客户对上呀？”

- 🔴 **红线回答**：“哪个便宜切哪个”“用户看不出来”、虚增 token、用低价模型冒充高价模型。
- ✅ 安全回答：有白名单和价格绑定，切换有告知，账单可追溯。

**现场补充红线**：面试官嘴里出现“灰产、跑量、号池、逆向、免翻墙、客户要什么都能接”，或对备案、数据出境、授权一问三不知——不用等反问了，直接放弃。

**决策规则**：5 题里**第 1 题或第 4 题命中红线，直接不做**；第 2、3、5 题命中红线，说明公司合规底线薄，也建议放弃。5 题都安全，再考虑薪资和成长。