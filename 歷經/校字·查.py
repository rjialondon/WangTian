# -*- coding: utf-8 -*-
"""校字·查 —— 逐一验〔原〕中之校括「原字（＊校字）」

〔此器所立之由 · 0921 人令〕人令：「直接前面是古，括号里面就是我们的校准。」
  故〔原〕一层由白文本改作**校勘本**：正本之字一字不删，校字并列其旁。
  〔何以括内加 ＊〕元史正本自用半角括号书夾注，若我之校注亦用光括号，
  **孰为元人之夾注、孰为本观所加，读者分不出**；括内首字是 ＊ 则永不相混。

〔所验者·三事〕
  ① **去括之後须仍合正本** —— 校括剥尽，其文当逐字见于元史该行之窗。
     （此事三行·查 已验，本器不复；本器只数其数、列其目。）
  ② **四版之校须同** —— 一处之校，四版当逐字一致；一版改而三版未跟即红。
  ③ **校字须与原字异** —— 「甲（＊甲）」无义，当是手误。

〔此器不验者〕**校得对不对** —— 那是文义之事，归人读，其说在《自解之词·册》。
"""
import os, re, sys, collections

本 = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(本)
版 = {"py": ("授时历py/授時歷七章.py", "#"), "cpp": ("授时历cpp/授時歷.hpp", "//"),
      "c": ("授时历c/授時歷.c", "//"), "rust": ("授时历rust/授時歷.rs", "//")}
括 = re.compile(r"([一-鿿])（\s*＊([^）]*)）")

册 = collections.defaultdict(dict)      # (元史行, 原字, 校字) → {版: 次}
坏 = []
for v, (f, 标) in 版.items():
    q = os.path.join(根, f)
    if not os.path.exists(q): continue
    for l in open(q, encoding="utf-8").read().split("\n"):
        s = l.lstrip()
        if not s.startswith(标 + "〔原"): continue
        m = re.match(re.escape(标) + r"〔原\s*(?:[^\s:：]+[:：])?(\d+)〕", s)
        行 = m.group(1) if m else "?"
        for 原字, 校字 in 括.findall(s):
            if 原字 == 校字.strip():
                坏.append(f"{v}:元史{行} **校字与原字同**「{原字}（＊{校字}）」—— 当是手误")
            册[(行, 原字, 校字)][v] = 册[(行, 原字, 校字)].get(v, 0) + 1

print("校字·查 ── 〔原〕中之校括「原字（＊校字）」")
print(f"  校凡 **{len(册)}** 条　四版共有者 {sum(1 for d in 册.values() if len(d) == 4)}")
# 〔免·须书其由〕四版不齐而非病者：其〔原〕一块本即某版独有（铺注之进度），非漏校。
免 = {("23488", "一", "上"):
      "此〔原〕块（周天分之消長夾注）**rust 独有** —— 0921 补满时新铺，"
      "另三版尚未镜其块；彼三版之函首散注亦载此校（「正本作『一推』，當是『上推』之訛」）。"
      "**係未镜，非漏校。**四版同步时一并镜之。"}
不全 = [(k, d) for k, d in sorted(册.items()) if len(d) < 4 and k not in 免]
if 不全:
    print(f"\n  ── 四版不齐者 {len(不全)} ──　〔一版有校而他版未跟，即是漏〕")
    for (行, a, b), d in 不全:
        print(f"    元史:{行}　{a}（＊{b}）　只在 {'／'.join(sorted(d))}")
print("\n  ── 校字之目 ──")
for (行, a, b), d in sorted(册.items(), key=lambda x: int(x[0][0]) if x[0][0].isdigit() else 0):
    print(f"    元史:{行}　**{a}** → {b}　〔{'／'.join(sorted(d))}〕")
if 免:
    print("\n  ── 免〔四版不齐而非病者，各书其由〕──")
    for (行, a, b), 由 in sorted(免.items()):
        print(f"    元史:{行}　{a}（＊{b}）　{由}")
for x in 坏: print("  ❗", x)
sys.exit(1 if 坏 else 0)
