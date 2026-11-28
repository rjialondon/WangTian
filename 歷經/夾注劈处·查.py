# -*- coding: utf-8 -*-
"""夾注劈处之查 —— 凡歷經原文中「)(」相邻者，验其是否刻本换行所致。

〔何以立此器〕歷經九十三术之中，二十处夾注在正本里呈「…)(…」相邻之形，
  如「上考者中積内加所)(求閏餘減轉應…」—— 断在「加所／求閏餘」之间，
  单看哪一半都不成话。**此係刻本换行时各半自带一括号，非注有二。**

〔何以须机验·非为好看〕不验则有二险：
  其一 **外来读者疑本观转录有失** —— 此形最像抄漏，须有据可指。
  其二 **本观自己读错** —— 若某处当真是两条夾注，而我以「换行」一概释之，
       即以一个顺口的解释掩了一处真分歧。故逐处求其在正本之实证：
       前半须正是某行之末（以「)」收），後半须正是次行之首（以「(」起）。
       **得证者方可谓行断；不得证者留作疑，不得并入。**

用法：python3 夾注劈处·查.py [--列]
"""
import re, os, sys

本 = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(本)
正 = open(os.path.join(根, "藏经阁/房/礼部/元史.md"), encoding="utf-8").read().split("\n")
行 = [l.rstrip("\n").split("\t") for l in open(os.path.join(本, "歷經原文.tsv"), encoding="utf-8")
      if not l.startswith("#")]
劈 = [(int(r[1]), r[2], r[3]) for r in 行 if len(r) > 3 and ")(" in r[3]]

窗 = 40      # 一术之文可长达数十行（如 24253 求五星定合定積定星），窗须容之
断, 疑 = [], []
for 号, 名, 文 in 劈:
    for m in re.finditer(r"\)\(", 文):
        左 = 文[:m.start()].split("(")[-1][-8:]
        右 = 文[m.end():].split(")")[0][:8]
        击 = None
        for i in range(号 - 1, min(号 + 窗, len(正))):
            if (正[i].rstrip().endswith(左 + ")") and i + 1 < len(正)
                    and 正[i + 1].lstrip().startswith("(" + 右)):
                击 = i + 1; break
        (断 if 击 else 疑).append((号, 名, 左, 右, 击))

print(f"夾注劈处·查 ── 歷經 {len(劈)} 术之中，劈处 {len(断)+len(疑)} 处")
print(f"  **行断所致（正本有据）{len(断)}**　留疑 {len(疑)}")
if "--列" in sys.argv:
    for 号, 名, 左, 右, 击 in 断:
        print(f"    {号} {名:<20} 正本 {击} 行断：…{左})｜({右}…")
for x in 疑:
    print(f"    ❓ {x[0]} {x[1]}　…{x[2]})｜({x[3]}… —— **未得正本之证，不得以行断释之**")
sys.exit(1 if 疑 else 0)
