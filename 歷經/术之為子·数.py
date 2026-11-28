# -*- coding: utf-8 -*-
"""术之為子 —— 九十三术之中，哪些**本身是别的术的零件**。

〔缘起·人问〕「是不是後做的某些公式，可以作为之前做的公式内的算子的一部分？」
  一查乃见：**本观原只分两层（算子 · 术），而实有三层。**
    〇之一 **算子** —— 元史之词，最小之件（十三子）
    **中层 术之為子** —— 本係一术，而为别术所唤（今三十一术）
    一至七 **术** —— 九十三术

〔何以要标出这一层〕读者若不知「天正冬至」被七术所唤、「盈縮差」被七术所唤，
  则读到第七章时，仍以为每术各自独立；**而实则前六章之骨，多半已在其中。**
  又：一子若误，其误不止于一术 —— **此层正是「一处错、多处歪」之所在**。

〔此器之限〕所数者係**本码之调用**，非元史之文。元史不言某术唤某术，
  其相唤係本观依文义落码时所成。**故此层係读法之产物，非原文之明言** ——
  与〔白〕同属後世解释层，只是它可由码自数，不由人手填。
"""
import re, os, sys, collections

本 = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(本)
# 〔0921 加固〕此器以 `名(` 认调用点，而注中亦多此形（py 今无〔式〕注故未中，
#   然〔式〕将镜入四版，届时必中）。故先去整行之注 —— **器扫码，勿扫注**。
码 = "\n".join(x for x in open(os.path.join(根, "授时历py", "授時歷七章.py"),
                              encoding="utf-8").read().split("\n")
               if not x.lstrip().startswith("#"))

术函 = {}
for l in open(os.path.join(本, "歷經·术码对照.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    c = l.rstrip("\n").split("\t")
    if len(c) > 4 and c[3].strip():
        for n in c[3].split("／"):
            n = n.split("〔")[0].strip()
            if n: 术函[n] = (c[1], c[2])          # 函名 → (章, 术名)

函 = set(re.findall(r"^def ([^\s(]+)", 码, re.M))
体, cur = {}, None
for l in 码.split("\n"):
    m = re.match(r"^def ([^\s(]+)", l)
    if m: cur = m.group(1); 体[cur] = [l]
    elif cur: 体[cur].append(l)
体 = {k: "\n".join(v) for k, v in 体.items()}

被唤 = collections.Counter(); 唤者 = collections.defaultdict(list)
for k, v in 体.items():
    for n in 术函:
        if n != k and n in 函 and re.search(r"(?<![\w·])" + re.escape(n) + r"\s*\(", v):
            被唤[n] += 1
            if k in 术函: 唤者[n].append(术函[k][1])

子 = [(n, c) for n, c in 被唤.most_common() if c >= 2]

if __name__ == "__main__":
    print(__doc__.split("〔此器之限〕")[0].strip().split('"""')[-1].strip())
    print(f"\n术之為子 ── 九十三术之中，**{len(子)} 术兼为零件**（为二术以上所唤者）\n")
    for n, c in 子:
        章, 名 = 术函[n]
        print(f"  {名:<22}〔{章}〕　**{c} 术唤之**")
    print(f"\n  ── 兼为零件者 {len(子)} 术 ──")
