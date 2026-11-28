# -*- coding: utf-8 -*-
import pathlib, sys

P = pathlib.Path(r"D:\FrontEnd\GitMd\Blog.md")
lines = P.read_bytes().decode("utf-8").split("\n")

def norm(t):
    return t.replace("\u00a0", " ").strip()

RULES = [
    (
        "先有「没优化过」的那一版",
        "1. **先有优化前的版本。** 功能写完、一项优化都没加的时候，代码本身就是「优化前」的版本；后来把它保留成一条构建路径（`vite build --mode naive`，产物进 `dist-naive`），随时能构建出来。它不是我事后造的慢版，也不会像 git 标签那样随着文章内容更新而漂移。没有它，后面的数字都不成立。",
    ),
    (
        "顺序是先有「没优化过」的那一版",
        "顺序是这样：先把功能写完——那时候还没有任何优化，代码本身就是「优化前」的版本；然后一项一项往上加优化，每加一项重新构建、重新部署、重新测。后来把「优化前」那一版保留成一条构建路径，慢版用 `vite build --mode naive` 构建出来（产物进 `dist-naive`、挂在 `/Blog/naive/`），快版就是加了优化那一套。保留它只是为了随时能重建对照，不是维护两个产品——所以两版同源，只差「优化加没加」这一个变量。这也是 `vite.config.ts` 里那个 `mode === 'naive'` 分支存在的原因：它不是一个「优化开关」，是把未优化的那套实现保留成一条可构建的路径。",
    ),
    (
        "一项优化一次提交、一个标签",
        "2. **一项优化一次提交、一个标签。** `v1-webp`、`v2-srcset`、`v3-lazy`……每改一项就打一个 tag，出问题能单独回到某一项之前；同时把这一项的 Lighthouse JSON 一起提交，tag 和数据一一对应。**这些 tag 管的是过程回溯，不是对照基线**——基线永远由「优化前」那条构建路径现构建。",
    ),
]

hits = {k: 0 for k, _ in RULES}
out = []
for ln in lines:
    n = norm(ln)
    done = False
    for key, new in RULES:
        if key in n:
            hits[key] += 1
            out.append(new)
            done = True
            break
    if not done:
        out.append(ln)

print(hits)
if any(v != 1 for v in hits.values()):
    raise SystemExit("命中数不为 1，未写入")

s = "\n".join(out)
P.write_bytes(s.encode("utf-8"))
print("lines", s.count("\n") + 1, "| CRLF", s.count("\r\n"))
