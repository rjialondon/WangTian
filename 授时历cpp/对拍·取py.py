# -*- coding: utf-8 -*-
"""
自 py 版取与 cpp 版同样之量，出同格之 TSV，供逐行 diff
　　python3 对拍·取py.py > /tmp/py.tsv
　　./授時歷 --对拍      > /tmp/cpp.tsv
　　diff /tmp/py.tsv /tmp/cpp.tsv
"""
import os, io, contextlib, importlib.util as u

此 = os.path.dirname(os.path.abspath(__file__))
py版 = os.path.join(此, "..", "授时历py", "授時歷七章.py")
sp = u.spec_from_file_location("s", py版)
m = u.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)

print("#\t授時歷对拍\tv1")
for 年 in (-883, -655, -522, 435, 724, 1007, 1277, 1280, 1281, 1500, 2026):
    for 名, 档 in (("天正冬至", "原文"), ("天正冬至無消長", "無消長"), ("天正冬至新勘", "新勘")):
        日, 分 = m.天正冬至(年, 档)
        print(f"{名}\t{年}\t{日}\t{分:.4f}")
for 年 in (1277, 1281):
    日, 分, 閏餘, 积 = m.天正經朔(年)
    print(f"天正經朔\t{年}\t{日}\t{分:.4f}\t{閏餘:.4f}\t{积}")
for h in (0.0, 100000.0, 500000.0, 900000.0, 1500000.0, 2500000.0, 3500000.0):
    v, n = m.盈縮差(h)
    print(f"盈縮差\t{h:.0f}\t{1 if n=='盈' else 0}\t{v:.8f}")
for t in (0.0, 30000.0, 70000.0, 137773.0, 170000.0, 210000.0, 275000.0):
    v, n, 行度 = m.遲疾差(t)
    print(f"遲疾差\t{t:.0f}\t{1 if n=='疾' else 0}\t{v:.8f}\t{行度:.4f}")
for r in m.定朔(1281, 13):
    s, sn = r["盈縮"]; c, cn = r["遲疾"]
    print(f"定朔\t{r['經']:.4f}\t{r['定']:.4f}\t{s:.8f}\t{1 if sn=='盈' else 0}"
          f"\t{c:.8f}\t{1 if cn=='疾' else 0}\t{r['行度']:.4f}\t{r['改正']:.6f}")
for i, (日, 分) in enumerate(m.次氣(1281, 24)):
    print(f"次氣\t{i}\t{日}\t{分:.4f}")
for L in (0.0, 30.0, 60.0, 91.314375, 120.0, 182.62875, 250.0, 300.0, 360.0):
    a = m.黃道積度轉赤道(L)
    print(f"黃赤\t{L:.6f}\t{a:.6f}\t{m.赤道積度轉黃道(a):.6f}")
for n in range(24):
    L = n * (m.週天度 / 24)
    g, d, 外 = m.去極度(L)
    print(f"中星\t{n}\t{g:.6f}\t{d:.6f}\t{1 if 外 else 0}\t{m.半晝夜分(L):.4f}")
for r in m.交食(1281):
    print(f"交食\t{r['月']}\t{1 if r['望'] else 0}\t{r['日']}\t{r['甚分']:.4f}"
          f"\t{r['交定']:.6f}\t{r.get('去交',0):.6f}\t{r.get('食分',0):.6f}"
          f"\t{r['行度']:.4f}\t{r['定度']:.6f}"
          f"\t{1 if r.get('陰陽')=='陰' else 0}\t{1 if r.get('前後')=='前' else 0}")
for 星 in ("木","火","土","金","水"):
    r = m.平合定積(星, 1281); 差, 名 = r["盈縮"]
    print(f"平合\t{星}\t{r['中積']:.6f}\t{r['入歷']:.6f}\t{差:.8f}"
          f"\t{1 if 名=='盈' else 0}\t{r['定積']:.6f}\t{r['日辰']}")
    段, 末日, 末度 = m.諸段(星, 1281)
    for 名2, 積日, 積度, 初, 限 in 段:
        print(f"諸段\t{星}\t{名2}\t{積日:.4f}\t{積度:.4f}\t{初:.4f}")
    print(f"一周\t{星}\t{末日-段[0][1]:.6f}\t{末度:.6f}")
for 星 in ("木","火","土","金","水"):
    for h in (0.0, 45.0, 91.0, 182.0, 250.0, 330.0):
        v, n = m.五星盈縮差(星, h)
        print(f"五星盈縮\t{星}\t{h:.1f}\t{1 if n=='盈' else 0}\t{v:.8f}")
for 星 in ("木","火","土","金","水"):
    for 名, p, 增, 初, 末, 日差 in m.諸段增減差(星):
        print(f"段差\t{星}\t{名}\t{p:.8f}\t{增:.8f}\t{初:.8f}\t{末:.8f}\t{日差:.8f}")
    v = m.每日星行(星, 1)
    if v: print(f"每日行\t{星}\t{len(v)}\t{v[0]:.8f}\t{v[-1]:.8f}")
for d in (0.0, 100.0, 200.0, 300.0):
    限, 盈 = m.見伏入盈縮歷(d)
    print(f"見伏歷\t{d:.0f}\t{限:.6f}\t{1 if 盈 else 0}")
r = m.白道交周(1281)
日辰, 分, 平交日, _ = m.正交日辰(1281)
黃道正交, 距後度 = m.正交黃道月度(1281)
限, 冬至後 = m.正交二至後限(黃道正交)
定差, 距差, 定限度 = m.定差距差定限度(限, 冬至後)
内外, 白定差 = m.白道出入赤道(定差, 冬至後)
print(f"白道\t{日辰}\t{分:.4f}\t{平交日:.6f}\t{黃道正交:.6f}\t{限:.6f}"
      f"\t{1 if 冬至後 else 0}\t{定差:.6f}\t{距差:.6f}\t{定限度:.6f}"
      f"\t{内外:.6f}\t{白定差:.8f}")
for t2 in (0.0, 15.0, 30.0, 45.0, 60.0, 75.0, m.象限):
    g1, _ = m.白道去極度(t2, 白定差, True)
    g2, _ = m.白道去極度(t2, 白定差, False)
    print(f"白道去極\t{t2:.6f}\t{g1:.6f}\t{g2:.6f}")
for 名2, 行, 日, 分2 in m.五行用事(1281):
    print(f"用事\t{名2}\t{行}\t{日}\t{分2:.4f}")
for i, v in m.中氣去經朔(1281, 13):
    print(f"中氣去朔\t{i}\t{v:.6f}")
for i, (氣, j, 候, 日, 分) in enumerate(m.逐候(1281)):
    print(f"候\t{i}\t{氣}\t{j}\t{候}\t{日}\t{分:.4f}")
for L in (0.0, m.半歲周度):
    半 = m.半晝夜分(L); 半夜 = m.半日周 - 半
    晝, 夜 = m.晝夜刻(半夜)
    日出, 日入, 晨, 昏 = m.日出入晨昏(半夜)
    更率, 點率 = m.更點率(晨)
    _, _, 更差度 = m.距中度更差度(晨)
    print(f"二至\t{L:.5f}\t{晝:.4f}\t{夜:.4f}\t{日出:.4f}\t{日入:.4f}"
          f"\t{更率:.4f}\t{點率:.4f}\t{更差度:.6f}")
