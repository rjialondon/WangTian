# -*- coding: utf-8 -*-
"""裸码·查 —— 量一版之「注之覆盖」：哪些码行前后无〔原〕无〔白〕。

〔何以立此器 · 0921〕内查三十九条，验的都是**器能验的**：
  引得真不真（三行·查／引文·查）· 纸与源齐不齐（诸器生纸）· 数合不合（诸率·式·验）。
  而「这一行码有没有人解释过」，**从来没有一条器问过**。
  `五层·查` 看似管这事，其实它**以术为单位**：一术若有数函（求遲疾差 → 遲疾差／遲疾差_又術），
  只主函有〔原〕即算齐 —— **副函一字无注，它也报绿**。此器补之，逐函逐行地问。

〔判法〕**注之单位是「一句」，不是「一行」**：一句若跨数行（`定合位 { … }` 占五行、
  `let (a, b, c) = (…, …, …)` 占两行），注只能挨着其中一行，余行非其无注，乃同一句耳。
  故只计**起句之行**：上一码行以 `;` `{` `}` 收者，下一码行方为新句；否则係续行，不另计。
  起句之行若非注、非空、非纯标点（`}` `);` `} else {` 之属）、非签名行，
  则为「可注之码句」；其前后三行之内若既无〔原〕亦无〔白〕，谓之**裸**。
  〔0921 改判之由〕初法逐行计之，遂有「一句五行、注挨一行而余四行报裸」之事 ——
  **那不是无注，是量错了单位**。改判之後其数由 59 降至今数；
  **降的是量法之误，不是铺的注** —— 两者不可混记。
〔此器之限〕它只数「有没有注」，**不问注得对不对、够不够**。
  注之对错归三行·查与人读；此器只管「有没有人说过话」。

〔今状 · 0921〕**全裸 0**（无一句无人说过话）· 裸 32（有散注而未挂元史文）。
  起手之数：逐行计之为 190（其中全裸 88）。**190 → 59 係铺出来的，59 → 48 係量法改的**
  （由逐行改为逐句），**二者不可混记**；今 32 係其後续铺之果。

用法：python3 裸码·查.py          # 全表
      python3 裸码·查.py --简     # 只出总数（内查用）
"""
import re, os, sys

本 = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(本)
rs = os.path.join(根, "授时历rust/授時歷.rs")
窗 = 3                                   # 前后三行之内

术码 = {}
for l in open(os.path.join(本, "歷經·术码对照.tsv"), encoding="utf-8"):
    p = l.rstrip("\n").split("\t")
    if len(p) >= 5 and p[0].isdigit():
        for f in re.split("[·／/]", p[3]):
            if f.strip(): 术码[f.strip()] = p[2]

L = open(rs, encoding="utf-8").read().split("\n")
块, i = {}, 0
while i < len(L):
    m = re.match(r"^pub fn ([一-鿿\w]+)\s*[(<]", L[i])
    if m:
        d, j, 开 = 0, i, False
        while j < len(L):
            t = re.sub(r"//.*", "", L[j]); d += t.count("{") - t.count("}")
            if "{" in t: 开 = True
            if 开 and d <= 0: break
            j += 1
        块[m.group(1)] = (i + 1, L[i:j + 1]); i = j + 1
    else: i += 1

报 = []
for f, (行0, ls) in 块.items():
    if f not in 术码: continue
    码, 裸, 全裸, 原n, 白n, 前码 = 0, [], [], 0, 0, None
    for k, x in enumerate(ls):
        s = x.strip()
        if s.startswith("//"):
            if "〔原" in s: 原n += 1
            elif "〔白〕" in s: 白n += 1
            continue
        if k == 0: continue
        if not s or re.fullmatch(r"[){}\];,\s]*(else\s*\{)?", s): continue
        续 = 前码 is not None and not 前码.rstrip().endswith((";", "{", "}"))
        前码 = s
        if 续: continue                      # 同一句之续行，不另计
        码 += 1
        邻 = ls[max(0, k - 窗):k + 窗 + 1]
        if not any("〔原" in y or "〔白〕" in y for y in 邻):
            裸.append(行0 + k)
            # 全裸 ＝ 连散注（无标之白话注）亦无 —— **真没人说过话**
            if not any(y.strip().startswith("//") for y in 邻): 全裸.append(行0 + k)
    报.append(dict(函=f, 术=术码[f], 行=行0, 码=码, 原=原n, 白=白n, 裸=裸, 全裸=全裸))

缺表 = [f for f in 术码 if f not in 块]
裸合 = sum(len(r["裸"]) for r in 报)
全裸合 = sum(len(r["全裸"]) for r in 报)
无原 = [r for r in 报 if r["原"] == 0]

if "--简" in sys.argv:
    print(f"裸码 {裸合} 行（其中**全裸** {全裸合}）／可注 {sum(r['码'] for r in 报)} 行　"
          f"有裸之函 {sum(1 for r in 报 if r['裸'])}／{len(报)}　全无〔原〕之函 {len(无原)}")
    sys.exit(0)

print("裸码·查 ── 逐函逐行问「这行有没有人解释过」")
print(f"  rust 术函 {len(报)}　可注之码行 {sum(r['码'] for r in 报)}　"
      f"〔原〕{sum(r['原'] for r in 报)}　〔白〕{sum(r['白'] for r in 报)}")
print(f"  **裸码 {裸合} 行**（其中**全裸** {全裸合} 行 —— 连散注亦无）　有裸之函 {sum(1 for r in 报 if r['裸'])}／{len(报)}")
if 缺表: print(f"  〔表列而码中无此函〕{'／'.join(缺表)}")
if 无原:
    print(f"\n  ── 全无〔原〕之函 {len(无原)} ──"
          "　〔五层·查 以术计，一术数函者只问主函，故漏之〕")
    for r in sorted(无原, key=lambda x: x["行"]):
        print(f"     {r['行']:5} {r['函']:20} 术＝{r['术']}")
print(f"\n  ── 有裸之函（裸多者在前）──")
for r in sorted(报, key=lambda x: (-len(x["裸"]), x["行"])):
    if not r["裸"]: continue
    ls = "·".join(str(x) for x in r["裸"][:8]) + ("…" if len(r["裸"]) > 8 else "")
    print(f"     {r['行']:5} {r['函']:20} 码{r['码']:3} 原{r['原']:3} 白{r['白']:3} "
          f"裸{len(r['裸']):3} 全裸{len(r['全裸']):3}　{ls}")
