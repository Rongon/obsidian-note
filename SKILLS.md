# 已安装技能清单

本文件由 DSH 维护（Web 端 / 桌面端共用同一个技能目录）。

- 本文件位置：`D:\FrontEnd\GitMd\SKILLS.md`
- 技能目录：`C:\Users\13035\.agents\skills\`（全局技能根，DSH rank 500）
- 维护约定：每次新增或删除技能后，同步更新本文件
- 「是否需要主动使用」打 ✅ 的技能，frontmatter 写了 `disable-model-invocation: true`：不会出现在模型的技能目录里，模型永远不自动加载，只能你打 `/技能名` 主动调用；未打勾的模型可自行判断加载
- 第四列只对需要主动调用的技能填写（模型自动加载的技能，什么时候用它由描述决定，不需要你记）
- 最后核对：桌面端会话，磁盘 40 个目录，模型可见 36 个

## 技能列表

| 技能                              | 是否需要主动使用 | 一句话功能                                                  | 什么情况下使用                                                              |
| ------------------------------- | -------- | ------------------------------------------------------ | -------------------------------------------------------------------- |
| `audit-website`                 |          | 用 squirrelscan 审计网站（18 类 260+ 规则），出报告并驱动改代码            |                                                                      |
| `browser-use`                   |          | 直接用 CDP 驱动浏览器：自动化、抓取、测试、截图                             |                                                                      |
| `code-review`                   |          | 对某个固定点（commit / 分支 / tag）以来的改动做双轴评审：规范 + 规格            |                                                                      |
| `codebase-design`               |          | 深模块设计词汇：设计接口、找加深机会、划接缝                                 |                                                                      |
| `defuddle`                      |          | 从 HTML 页面里提出干净的 Markdown                               |                                                                      |
| `deploy-to-vercel`              |          | 把应用或网站部署到 Vercel                                       |                                                                      |
| `diagnosing-bugs`               |          | 难查 bug / 性能回归的诊断循环                                     |                                                                      |
| `find-skills`                   |          | 你不知道「做 X」该用哪个技能时，帮你搜并安装技能                              |                                                                      |
| `frontend-design`               |          | 给新 UI 定视觉方向：排版、气质，避开「模板感」                              |                                                                      |
| `grill-me`                      | ✅        | 只有一句话的空壳，转发给 `grilling` 干活                             | 计划已有大概、想被逐条追问压测时打 `/grill-me`；等价于 `/grilling`，后者少绕一层                 |
| `grilling`                      |          | 用「设计树 + 逐轮追问」逼你把计划或决定想透                                |                                                                      |
| `handoff`                       | ✅        | 把当前会话压缩成一份交接文档，给下一个 agent 接手                           | 会话快满了、要换到新会话接着干时打 `/handoff`；文档写到系统临时目录，不在项目里                        |
| `i-have-adhd`                   | ✅        | 把输出改造成 ADHD 友好：先给下一步动作、编号、每轮复述进度                       | 你在推进多步任务、需要每条回复都以「下一步」开头时打 `/i-have-adhd`；学习或发散讨论时说 `normal mode` 关掉 |
| `json-canvas`                   |          | 创建 / 编辑 .canvas（JSON Canvas）：脑图、流程图                    |                                                                      |
| `knap`                          |          | 用模板 + 结构化数据渲染 Markdown（JSON / CSV → 笔记）                |                                                                      |
| `modern-web-guidance`           |          | 检索现代 Web 平台写法：213 个用例 / 277 个特性，给原生替代方案与 Baseline 兼容建议 |                                                                      |
| `opencli-adapter-author`        |          | 给一个新网站写 OpenCLI adapter（从侦察到验证）                        |                                                                      |
| `opencli-autofix`               |          | opencli 命令挂掉时，自动修 adapter 并提 issue                     |                                                                      |
| `opencli-browser`               |          | 驱动真实 Chrome 窗口：看页面、填表、走登录流程、抽数据                        |                                                                      |
| `opencli-browser-sitemap`       |          | 带着站点 sitemap 上下文驱动网站，避免盲导航                             |                                                                      |
| `opencli-sitemap-author`        |          | 制作 / 维护 OpenCLI 的站点 sitemap                            |                                                                      |
| `opencli-usage`                 |          | OpenCLI 的总入口地图：有哪些能力、怎么找 adapter                       |                                                                      |
| `planning-with-files-zh`        |          | 多步骤任务的持久化文件规划：task_plan / findings / progress 落盘，跨会话不丢 |                                                                      |
| `prototype`                     |          | 做个一次性原型来回答一个设计问题（状态模型、逻辑、UI 长什么样）                      |                                                                      |
| `research`                      |          | 对着高可信一手资料调研，把结论落成仓库里的 Markdown                         |                                                                      |
| `resolving-merge-conflicts`     |          | 解决进行中的 git merge / rebase 冲突                           |                                                                      |
| `setup-pre-commit`              |          | 给仓库配 Husky + lint-staged(Prettier) + 类型检查 + 测试         |                                                                      |
| `skill-creator`                 |          | 创建、修改、评测 skill，还能给技能效果跑基准                              |                                                                      |
| `tabbit`                        |          | 通过 Tabbit 自带的 CLI 做浏览器导航、检查、交互与视觉验证                    |                                                                      |
| `tdd`                           |          | TDD 红绿循环参考手册：测行为不测实现、测试住在 seam                         |                                                                      |
| `teach`                         | ✅        | 在你的工作区里系统地教你一个新技能 / 概念（有状态、跨会话）                        | 你想系统学一门新东西、且愿意让它在这个目录里建学习档案时打 `/teach`                               |
| `ui-ux-pro-max`                 |          | UI/UX 设计智库：79 种风格、192 套配色、字体搭配、UX 准则                   |                                                                      |
| `vercel-cli-with-tokens`        |          | 用 token 认证操作 Vercel CLI（不用交互式登录）                       |                                                                      |
| `vercel-composition-patterns`   |          | React 组合模式，治「布尔 prop 爆炸」、做可复用组件 API                    |                                                                      |
| `vercel-optimize`               |          | Vercel 成本与性能优化（Next.js / SvelteKit / Nuxt）             |                                                                      |
| `vercel-react-best-practices`   |          | Vercel 官方的 React / Next.js 性能最佳实践                      |                                                                      |
| `vercel-react-native-skills`    |          | React Native / Expo 最佳实践（列表性能、动画、原生模块）                 |                                                                      |
| `vercel-react-view-transitions` |          | React View Transition API 的动画实现指南                      |                                                                      |
| `web-design-guidelines`         |          | 按 Web Interface Guidelines 审查 UI 代码（无障碍 / UX）          |                                                                      |
| `writing-guidelines`            |          | 按 Writing Guidelines 审查文档与文案                           |                                                                      |

共 40 个技能，其中 4 个需要你主动调用：`grill-me`、`handoff`、`i-have-adhd`、`teach`。

## DSH 自带技能（不在上面那个目录里，桌面端额外提供）

| 技能 | 一句话功能 |
| --- | --- |
| `diagnose-windows-sandbox-acl` | Windows 上遇到沙箱访问被拒时，检查并修复 ACL |
| `dsh-doc` | DSH 自身的事实：功能、设置、插件、预设、工具、技能的运作方式 |
| `genui` | dsh-ui 交互组件的语法与字段参考 |
| `office` | Office 文档总入口，按需选下面的细分技能 |
| `office-docx` | 创建 / 读取 / 编辑 Word 文档（.docx） |
| `office-export-pdf` | 把 Office 文档转成 PDF |
| `office-pptx` | 创建 / 读取 / 编辑 PowerPoint（.pptx） |
| `office-recalculate` | 刷新表格公式缓存并校验计算结果 |
| `office-render` | 渲染文档为图片、检查排版 |
| `office-xlsx` | 读取 / 创建 / 修改 Excel 工作簿（.xlsx） |

另有 `hatch-pet`、`meituan-spawn-ebusy-workaround` 也出现在当前模型目录里，但不在上面两个位置，来源未逐个核实。
