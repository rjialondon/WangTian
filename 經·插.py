# -*- coding: utf-8 -*-
"""經·插 —— 将歷經术文（〔經〕）插入每一术函之首。

〔何以立此器·0921 人核〕人问「rust 还缺不缺什么」，一查乃知：
  91 术函之中，函首有其术之全文者只 **40** —— 余 51 函无〔經〕。
  多係**一术数函之余函**（求盈縮差 → 盈縮差·盈縮差_又術·五星盈縮差·五星盈縮差_又術，
  其〔經〕只在主函），亦有主函而本无者。

〔所插者〕`〔經 元史:A-B〕术名` ＋ 其术文逐字（自 歷經原文.tsv，一字未改）。
  **术文之源只一处**（歷經原文.tsv，其本身自元史正本逐字取），故此层永不与正本相歧。

〔式→术→函 同法〕术之归函，自 歷經·术码对照.tsv 直取；一术数函者，其〔經〕各挂。

〔与函首旧注并行〕旧有之 `/// 元史:… 「…」` 係人手所书，或撮其要、或加案语；
  本器所插者係**逐字全文**，二者不相代 —— 旧注仍在，新〔經〕在其下、函之首行。

用法：python3 經·插.py --rust        → 插入（幂等：有则换，无则立）
      python3 經·插.py --rust --示   → 只印，不动文件
"""
import os, re, sys
根 = os.path.dirname(os.path.abspath(__file__))

# 术 → (首行, 末行, 术名, 术文)
术 = {}
for l in open(os.path.join(根, "歷經原文.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) > 3 and f[2].strip() and f[1].strip().isdigit():
        术[f[2].strip()] = (int(f[1]), f[3].strip())

术之函 = {}
for l in open(os.path.join(根, "歷經·术码对照.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) > 3 and f[3].strip():
        for n in f[3].split("／"): 术之函.setdefault(f[2].strip(), []).append(n.split("〔")[0].strip())
    elif len(f) > 4 and f[4].strip():
        术之函.setdefault(f[2].strip(), []).append(f[4].split("〔")[0].strip())

def 折(s, n=46):
    """术文长者折行 —— 只折其显，不改其字。"""
    return [s[i:i + n] for i in range(0, len(s), n)] or [""]

def 挂(路, 符="//"):
    L = open(路, encoding="utf-8").read().split("\n")
    # 一·去旧插（幂等）
    出 = []; i = 0
    while i < len(L):
        if L[i].lstrip().startswith(符 + "〔經 "):
            while i < len(L) and (L[i].lstrip().startswith(符 + "〔經 ")
                                  or L[i].lstrip().startswith(符 + "　　")): i += 1
            continue
        出.append(L[i]); i += 1
    L = 出
    名之位 = {m.group(1): i for i, l in enumerate(L) if (m := re.match(r"^pub fn ([一-鿿\w]+)", l))}
    单行 = {i for i, l in enumerate(L) if re.match(r"^pub fn ", l) and l.rstrip().endswith("}")}
    派 = {}
    for 术名, (行, 文) in 术.items():
        for n in 术之函.get(术名, []):
            if n in 名之位: 派.setdefault(名之位[n], []).append((行, 术名, 文))
    插 = 0; 出 = []
    for i, l in enumerate(L):
        块 = []
        if i in 派:
            for 行, 术名, 文 in sorted(派[i]):
                块.append(f"{符}〔經 元史:{行}〕{术名}")
                for x in 折(文): 块.append(f"{符}　　{x}")
                插 += 1
        if 块 and i in 单行:
            出 += 块; 出.append(l); continue
        出.append(l)
        if 块: 出 += ["    " + x for x in 块]
    return "\n".join(出), 插

if "--rust" in sys.argv:
    p = os.path.join(根, "授时历rust/授時歷.rs")
    s, n = 挂(p)
    if "--示" in sys.argv: print("\n".join(l for l in s.split("\n") if "〔經 " in l))
    else: open(p, "w", encoding="utf-8").write(s)
    print(f"  ✅ rust 插〔經〕{n} 处")
else: print(__doc__)
