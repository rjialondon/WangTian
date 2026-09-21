# -*- coding: utf-8 -*-
"""字面数·查 —— 码中之字面数，有没有据。

〔何以立此器 · 0921〕諸率有 `诸率·哑者·验` 管其真伪，數表有外校之靶，
  **而直接写在码里的数没人管**。`/ 478.0`、`* 10.0 / 239.0`、`91.3125 - 限`
  这类数若写错，四版对拍照不出（一处改错则四版皆错者不会照出，一版改错才照出），
  三行·查亦不问（它只验注不验码）。

〔判法〕取术函体内之字面数（去注之後），凡不在諸率之值中、亦不在**免表**者，
  看其前後 window 行之内有无注提及此数。**有注者过，无注者列。**
  —— 此器不判注得对不对，只问**有没有人为这个数说过话**。

〔免表之由〕0 1 2 3 4 0.5 10 100 1000 10000 60 之属係「百約之」「退一位」「倍之」
  「半之」「紀法六十」等古法之常数，其义自明且遍布全码，一一作注反成噪。
"""
import re, os, sys, collections

根 = os.path.dirname(os.path.abspath(__file__))
rs = os.path.join(根, "授时历rust/授時歷.rs")
窗 = 5
免 = {"0","1","2","3","4","5","6","7","8","9","0.5","10","100","1000","10000",
      "60","12","24","1e8","0.1","20","30","15","50","96"}

L = open(rs, encoding="utf-8").read().split("\n")
率 = {}
for x in L:
    m = re.match(r"pub const ([^\s:]+)\s*:\s*\w+\s*=\s*([-0-9._e]+)", x)
    if m: 率[m.group(1)] = m.group(2)
值 = {v.rstrip("0").rstrip(".") for v in 率.values()}

无据, 有据, 在函 = [], 0, False
for i, x in enumerate(L):
    if re.match(r"^pub fn ", x): 在函 = True
    elif x.startswith("}"): 在函 = False
    if not 在函: continue
    t = re.sub(r"//.*", "", x)
    for m in re.finditer(r"(?<![\w.])(\d+\.\d+|\d{3,})(?![\w.])", t):
        v = m.group(1)
        核 = v.rstrip("0").rstrip(".") if "." in v else v
        if 核 in 免 or v in 免 or 核 in 值: continue
        邻 = "".join(y for y in L[max(0, i - 窗):i + 窗 + 1] if y.lstrip().startswith("//"))
        # 注中直书此数，或书其去零之形，或书其汉字之形（如「四百七十八」），皆谓有据
        # 〔汉数之形〕古文书数有两形：逐字（「五千七百四十」）与十进（「一十八」「七十五」）。
        #   二形皆须会读，否则注里明明写着「七十五而一」，器仍报无据。
        汉 = {"0":"〇","1":"一","2":"二","3":"三","4":"四","5":"五",
              "6":"六","7":"七","8":"八","9":"九"}
        逐 = "".join(汉.get(c, c) for c in 核 if c.isdigit())
        十 = ""
        if 核.isdigit() and len(核) == 2:
            十 = (汉[核[0]] + "十" + (汉[核[1]] if 核[1] != "0" else ""))
        if 核 in 邻 or v in 邻 or 逐 in 邻 or (十 and 十 in 邻):
            有据 += 1
        else: 无据.append((i + 1, v, x.strip()[:52]))

print("字面数·查 ── 码中直书之数，前後五行内有无注为之说话")
print(f"  諸率 {len(率)} 条　所验之字面数 {有据 + len(无据)} 处　"
      f"**有据 {有据}**　**无据 {len(无据)}**")
if 无据:
    print("\n  ── 无据者 ──　〔器只问有无人说话，不问说得对不对〕")
    for 行, v, t in 无据: print(f"    rust:{行:5}　{v:>12}　{t}")
sys.exit(0)
