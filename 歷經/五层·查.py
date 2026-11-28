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

〔0921 四版镜像〕〔經〕〔式〕今四版皆有，故此器亦四版同查 ——
  只查 rust 者，三版之层缺了无人知。
  〔原〕〔白〕係手铺之活，四版各自为政，其数本不必同；此器只报，不判其齐。
"""
import os, re, sys
import 函之位 as 位器
本 = os.path.dirname(os.path.abspath(__file__))
根 = 位器.根
版 = [(v, 路, 符) for v, 路, 符, _落 in 位器.诸版]

术码 = {}
for l in open(os.path.join(本, "歷經·术码对照.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    f = l.rstrip("\n").split("\t")
    if len(f) > 3 and f[3].strip():
        for n in f[3].split("／"): 术码[n.split("〔")[0].strip()] = (f[1].strip(), f[2].strip())
    elif len(f) > 4 and f[4].strip():
        术码[f[4].split("〔")[0].strip()] = (f[1].strip(), f[2].strip())

坏 = 0
for v, p, 符 in 版:
    L = open(os.path.join(根, p), encoding="utf-8").read().split("\n")
    位 = 位器._扫(v, L)
    统 = {k: 0 for k in ("〔經 ", "〔式〕", "〔原", "〔白〕")}
    总 = 0; 缺 = {k: [] for k in 统}
    for 名 in sorted(术码):
        if 名 not in 位: continue
        # 〔0921 此器亦当用 择术函〕cpp 之 `諸段` 一名二函（2647 五参 · 2669 三参），
        #   其〔經〕〔式〕挂在**有元史头注**之 2669 上（經·插 依 择术函 所择）。
        #   而此器初版径取 `位[名][0]`（首见即取），看的是 2647 —— 遂报「cpp 缺 諸段 之經式」。
        #   **一条假红，而其根正是按名索物。**两处须用同一择法，否则一处挂、一处查不着。
        起, 单, _由 = 位器.择术函(L, 位[名])
        if 起 is None: continue
        i = 起
        总 += 1
        if v == "py":
            j = i + 1
            while j < len(L) and (not L[j].strip() or L[j][:1] in " \t"): j += 1
            j -= 1
        else:
            d, j, 开 = 0, i, False
            while j < len(L):
                t = re.sub(re.escape(符) + r".*", "", L[j]); d += t.count("{") - t.count("}")
                if "{" in t: 开 = True
                if 开 and d <= 0: break
                j += 1
        # 〔何以上溯 24 行〕rust 之〔經〕〔式〕在函身之内，余三版在函之上；
        #   一函之〔式〕可十余条（天正冬至 六式十二行），故上溯之窗须宽于 rust 之 8。
        域 = "\n".join(L[max(0, i - 24):j + 1])
        for k in 统:
            if k in 域: 统[k] += 1
            else: 缺[k].append(名)
    print(f"  {v} 术函 {总}")
    for k in ("〔經 ", "〔式〕", "〔原", "〔白〕"):
        ok = 统[k] == 总
        print(f"   {k.strip('〔〕 '):4} {统[k]:3}／{总}" + ("　✅" if ok else f"　**缺 {总-统[k]}**：" + "·".join(缺[k])))
        if not ok and k in ("〔經 ", "〔式〕"): 坏 += 1     # 經·式 可器补，缺即病
    if 缺["〔原"]:
        print(f"    〔原〕〔白〕之缺係**手铺之活，器不能代**（四版各自为政，其数不必同）。")
    print()
print(f"\n  ── {'✅ 經·式 二层皆齐' if not 坏 else f'❗ {坏} 层未齐'} ──")
sys.exit(1 if 坏 else 0)
