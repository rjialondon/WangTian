# -*- coding: utf-8 -*-
"""三行制之查 —— 逐行核「〔原〕」所引之古文是否确在元史正本之该行。

〔三行制〕一行代码，其下〔原〕引元史原文逐字，再下〔白〕以今语释之。
  //〔原 23356〕置所求距算
  //〔白〕先取距算：所求之年与历元相隔的年数。

〔此器所能验者与所不能验者〕**须分清，此係本器之本分**：
  〔原〕**可机验** —— 逐字比对 藏经阁/房/礼部/元史.md 之该行。引错、记错行、
        後人窜改，皆当场现形。标点係点校层，比对前两侧同去，不以标点作证。
  〔白〕**不可机验** —— 係地所拟之今语，属後世解释层（见 CLAUDE.md 锚点四级），
        永不得反压古文。本器只验其**在否**（有原必有白），不验其**对否**。
        白话之对错，留给读者 —— 这正是三行制之用。

用法：python3 三行·查.py [py|cpp|c|rust ...]     无参则遍查四版
"""
import sys, os, re

根 = os.path.dirname(os.path.abspath(__file__))
正本 = os.path.join(根, "藏经阁/房/礼部/元史.md")
文 = open(正本, encoding="utf-8").read().split("\n")

源 = {"py":   ["授時歷七章.py"],
      "cpp":  ["授時歷.hpp", "授時歷.cpp"],
      "c":    ["授時歷.h", "授時歷.c"],
      "rust": ["授時歷.rs"]}
标 = {"py": "#", "cpp": "//", "c": "//", "rust": "//"}

点校 = "，、。；：？！「」『』（）()〔〕[]　 *…"
def 净(s):
    return "".join(c for c in s if c not in 点校)

窗 = 12   # 原文硬换行，一术之句可跨数行；越窗即当疑

def 查(路, 前):
    原式 = re.compile(re.escape(前) + r"〔原\s*(\d+)〕(.+)$")
    白式 = re.compile(re.escape(前) + r"〔白〕")
    行 = open(路, encoding="utf-8").read().split("\n")
    合, 病 = 0, []
    for i, L in enumerate(行):
        m = 原式.search(L)
        if not m: continue
        号, 引 = int(m.group(1)), m.group(2).strip()

        # ①〔白〕须紧随其後（容〔原〕连叠与续行）
        j = i + 1
        while j < len(行) and 原式.search(行[j]): j += 1
        if not (j < len(行) and 白式.search(行[j])):
            病.append(f"{os.path.basename(路)}:{i+1}　〔原 {号}〕**无白话相随**")
            continue

        # ②〔原〕须逐字在正本该行（「…」谓其间有阙，依序求之）
        段 = [净(x) for x in 引.split("…") if 净(x)]
        got = None
        for 宽 in range(1, 窗 + 1):
            海 = 净("".join(文[号-1 : 号-1+宽]))
            p = 0; ok = True
            for 片 in 段:
                q = 海.find(片, p)
                if q < 0: ok = False; break
                p = q + len(片)
            if ok: got = 宽; break
        if got is None:
            病.append(f"{os.path.basename(路)}:{i+1}　〔原 {号}〕**正本无此文**：{引[:34]}")
        elif got > 1:
            合 += 1   # 原文硬换行所致，非病，但记其跨行
        else:
            合 += 1
    return 合, 病

版列 = sys.argv[1:] or ["py", "cpp", "c", "rust"]
总病 = []
print("三行·查 ── 〔原〕逐字对元史正本，〔白〕只验在否")
for 版 in 版列:
    c = p = 0; bs = []
    for f in 源[版]:
        q = os.path.join(根, f"授时历{版}", f)
        if not os.path.exists(q): continue
        a, b = 查(q, 标[版]); c += a; bs += b
    总病 += bs
    print(f"  {版:5} 三行 {c:3} 处　{'✅ 皆合正本' if not bs else f'❗{len(bs)}'}")
for b in 总病: print("   ", b)
sys.exit(1 if 总病 else 0)
