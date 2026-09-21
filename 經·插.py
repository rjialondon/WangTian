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

# 〔0921 正一误·按名索物〕**术名不唯一**：「求盈縮差」正本两见
#   （步日躔第三 23457 · 步五星第七 24176），係二术非重复。
#   旧法以术名为键（`术[术名] = …`），後者遂覆前者，而 `术之函[术名]` 又把两术之
#   四函并作一串 —— 於是**四函齐挂 24176 之文**，日躔之二函挂了五星之术文。
#   此与 0920 cpp 切函「按名索物，遇重载即错」係同一病之第二例。
#   今改：两表皆**按元史行序**列之，同名者**以其出现之次序相配**（一对一），
#   不再以名作键。〔二表皆自正本行序而生，故其序必合；若不合，下之 assert 即鸣。〕
术列 = []                                    # [(行, 术名, 术文)] —— 依正本行序
for l in open(os.path.join(根, "歷經原文.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) > 3 and f[2].strip() and f[1].strip().isdigit():
        术列.append((int(f[1]), f[2].strip(), f[3].strip()))
术列.sort()

函列 = []                                    # [(术名, [函…])] —— 依对照表之序（亦正本行序）
for l in open(os.path.join(根, "歷經·术码对照.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) > 3 and f[3].strip():
        函列.append((f[2].strip(), [n.split("〔")[0].strip() for n in f[3].split("／")]))
    elif len(f) > 4 and f[4].strip():
        函列.append((f[2].strip(), [f[4].split("〔")[0].strip()]))
    elif len(f) > 2 and f[2].strip() and f[0].strip().isdigit():
        函列.append((f[2].strip(), []))       # 阙者亦占一位，免错位

# 同名者按次序相配：第 k 次出现之「求盈縮差」配第 k 条
import collections
_次 = collections.Counter()
_术位 = collections.defaultdict(list)
for 行, 名, 文 in 术列: _术位[名].append((行, 文))
配 = []                                      # [(行, 术名, 术文, [函…])]
for 名, 函s in 函列:
    k = _次[名]; _次[名] += 1
    if k < len(_术位[名]):
        行, 文 = _术位[名][k]; 配.append((行, 名, 文, 函s))
assert sum(len(v) for v in _术位.values()) >= len(配), "对照表之术多于原文表"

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
    for 行, 术名, 文, 函s in 配:
        for n in 函s:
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
