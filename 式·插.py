# -*- coding: utf-8 -*-
"""式·插 —— 将 歷經·式.tsv 之式插入码中，令一术之内五层俱全。

〔何以立此器·0921 人问〕人问：「每个各自部件内，有原文，有公式，有白话，
  有代码，有句的注释 —— 是这个样子么？」一核乃知**不是**：
  码内只有〔原〕〔白〕与码，**式在 歷經·式.tsv 一件之中，不在码内**。
  盖 0920 立式时按「式只写一遍，机器自其形求值」设计，式·验.py 径读 TSV，
  故式未曾入码。**今补之：式亦入码，而其源仍只一处（TSV），此器自 TSV 生之。**

〔一术之五层〕
  〔經〕术之全文（函首所引）· **〔式〕其算之符号式（本器所插）** ·
  〔原〕逐句之古文（挂元史行号）·〔白〕其今语 · 码

〔式之源只一处〕本器**不写式**，只自 `歷經·式.tsv` 取而插之 ——
  改式只改 TSV，重跑此器即可。**故式在码内与在 TSV 内永不相歧**（内查有条验之）。

用法：python3 式·插.py --rust        → 插入 授时历rust/授時歷.rs（幂等：有则换，无则立）
      python3 式·插.py --rust --示   → 只印其将插之文，不动文件
"""
import os, re, sys, collections
根 = os.path.dirname(os.path.abspath(__file__))

式 = collections.defaultdict(list)
for l in open(os.path.join(根, "歷經·式.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) >= 3 and f[0].strip().isdigit():
        式[int(f[0])].append((f[1].strip(), f[2].strip(), (f[3] if len(f) > 3 else "").strip()))

标 = "//〔式〕"
尾 = "//  〔式之源在 歷經·式.tsv，本行由 式·插.py 所生 —— 改式只改 TSV〕"

def 挂(路, 符="//"):
    L = open(路, encoding="utf-8").read().split("\n")
    # 一·先去旧插之块（幂等）
    出 = []; i = 0
    while i < len(L):
        if L[i].lstrip().startswith(符 + "〔式〕"):
            while i < len(L) and (L[i].lstrip().startswith(符 + "〔式〕")
                                  or L[i].lstrip().startswith(符 + "  ")
                                  or L[i].lstrip().startswith(符 + "  〔式之源")):
                i += 1
            continue
        出.append(L[i]); i += 1
    L = 出
    # 二·逐函定其元史行，插其式
    # 〔一式只挂一函·且挂其区间最窄者〕多函之首注常挂同一术之锚
    #   （如 入盈縮 之注挂 23453-23466 整段，遂把 盈縮差 之式先抢了）。
    #   故二规：① 一式只挂一函；② 先尽区间窄者，後及宽者。
    #   又：**式插于 `pub fn` 之後第一行**（函之内），不插于其前 ——
    #   插于前则落在上一函之尾，读者必误。
    def 区於(k0):
        区 = []
        for j in range(k0 - 1, max(-1, k0 - 32), -1):
            t = L[j].strip()
            if t.startswith(("///", "//")):
                for x in re.finditer(r"元史:(\d+)(?:-(\d+))?", L[j]):
                    a = int(x.group(1)); b = int(x.group(2) or a)
                    区.append((a, b))
            elif t: break
        return 区

    函位 = [(i, m.group(1), 区於(i)) for i, l in enumerate(L)
            if (m := re.match(r"^pub fn ([一-鿿\w]+)", l))]
    # 〔何函收何式·以「区间之贴近」定之〕
    #   一式之行号 k，凡其区间含 k 之诸函，取**其区间最贴近 k 者**
    #   （贴近 ＝ k − a 最小，即该函之锚正是此式所出之术）。
    #   〔0921 实证〕若只以「区宽」为序，则 入盈縮（锚 元史:23454，宽 0）
    #   会先取走 23457 之盈縮差三式 —— **宽 0 者未必就该收该行以外之式。**
    派 = {}
    for k in sorted(式):
        候 = [(i, 名, 区) for i, 名, 区 in 函位 if any(a <= k <= b for a, b in 区)]
        if not 候: continue
        def 贴(t):
            return min((k - a for a, b in t[2] if a <= k <= b), default=10 ** 6)
        i, 名, _ = min(候, key=贴)
        派.setdefault(i, []).extend(式[k])
    # 〔单行之函·式插其前〕`pub fn f(..) -> T { .. }` 一行成函者，
    #   若插于其後即落在函外（读者必误）。故单行者插其**前**，多行者插其**内**。
    单行 = {i for i, l in enumerate(L)
            if re.match(r"^pub fn ", l) and l.rstrip().endswith("}")}
    插 = 0; 出 = []
    for i, l in enumerate(L):
        if i in 派 and i in 单行:
            缩 = ""
            for 式名, 式文, 域 in 派[i]:
                出.append(f"{缩}{符}〔式〕{式名}：{式文}")
                if 域: 出.append(f"{缩}{符}       〔域〕{域}")
                插 += 1
            出.append(f"{缩}{符}  〔式之源在 歷經·式.tsv，本行由 式·插.py 所生 —— 改式只改 TSV〕")
            出.append(l); continue
        出.append(l)
        if i in 派 and i not in 单行:
            for 式名, 式文, 域 in 派[i]:
                出.append(f"    {符}〔式〕{式名}：{式文}")
                if 域: 出.append(f"    {符}       〔域〕{域}")
                插 += 1
            出.append(f"    {符}  〔式之源在 歷經·式.tsv，本行由 式·插.py 所生 —— 改式只改 TSV〕")
    return "\n".join(出), 插

if "--rust" in sys.argv:
    p = os.path.join(根, "授时历rust/授時歷.rs")
    s, n = 挂(p)
    if "--示" in sys.argv:
        print("\n".join(l for l in s.split("\n") if "〔式〕" in l))
    else:
        open(p, "w", encoding="utf-8").write(s)
    print(f"  ✅ rust 插式 {n} 条")
else:
    print(__doc__)
