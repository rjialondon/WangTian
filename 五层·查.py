# -*- coding: utf-8 -*-
"""五层·查 —— 每一术函之内，〔經〕〔式〕〔原〕〔白〕码 五层齐否。

〔何以立此器·0921 人核〕人问「rust 还缺不缺什么」。一查乃知：
  91 术函之中，〔式〕只 59 · 〔經〕只 40 · 〔原〕79 · 〔白〕79 ——
  **「五层并陈」係头部导读所许，而码中远未齐。**
  今立 式·插.py（式→术→函 三段直对）与 經·插.py（术文逐字），
  〔經〕〔式〕皆补至 91／91；而〔原〕〔白〕係**手铺之活**，器不能代。

〔所验者〕逐术函，四层在否（码自不待验）。**缺者列其名，不掩。**
〔限〕只问其在否，不问其是否铺满（一术或有十句而只铺其三，此器不能辨）——
  逐句之验归 三行·查（〔原〕逐字合正本）与 交付清单（逐术之状）。

用法：python3 五层·查.py        → 报其齐否，有缺则 exit 1
"""
import os, re, sys
根 = os.path.dirname(os.path.abspath(__file__))
版 = [("rust", "授时历rust/授時歷.rs", ("///", "//"))]

术码 = {}
for l in open(os.path.join(根, "歷經·术码对照.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) > 3 and f[3].strip():
        for n in f[3].split("／"): 术码[n.split("〔")[0].strip()] = (f[1].strip(), f[2].strip())
    elif len(f) > 4 and f[4].strip():
        术码[f[4].split("〔")[0].strip()] = (f[1].strip(), f[2].strip())

坏 = 0
for v, p, _ in 版:
    L = open(os.path.join(根, p), encoding="utf-8").read().split("\n")
    统 = {k: 0 for k in ("〔經 ", "〔式〕", "〔原", "〔白〕")}
    总 = 0; 缺 = {k: [] for k in 统}
    for i, l in enumerate(L):
        m = re.match(r"^pub fn ([一-鿿\w]+)", l)
        if not m or m.group(1) not in 术码: continue
        总 += 1
        d, j, 开 = 0, i, False
        while j < len(L):
            t = re.sub(r"//.*", "", L[j]); d += t.count("{") - t.count("}")
            if "{" in t: 开 = True
            if 开 and d <= 0: break
            j += 1
        域 = "\n".join(L[max(0, i - 8):j + 1])
        for k in 统:
            if k in 域: 统[k] += 1
            else: 缺[k].append(m.group(1))
    print(f"  {v} 术函 {总}")
    for k in ("〔經 ", "〔式〕", "〔原", "〔白〕"):
        ok = 统[k] == 总
        print(f"   {k.strip('〔〕 '):4} {统[k]:3}／{总}" + ("　✅" if ok else f"　**缺 {总-统[k]}**：" + "·".join(缺[k])))
        if not ok and k in ("〔經 ", "〔式〕"): 坏 += 1     # 經·式 可器补，缺即病
    if 缺["〔原"]:
        print(f"\n  〔原〕〔白〕之缺係**手铺之活，器不能代** —— 见 铺注·清单.md 之〈余九函〉。")
print(f"\n  ── {'✅ 經·式 二层皆齐' if not 坏 else f'❗ {坏} 层未齐'} ──")
sys.exit(1 if 坏 else 0)
