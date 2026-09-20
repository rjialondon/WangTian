# -*- coding: utf-8 -*-
"""三行对照纸之生 —— 把古文、白话、码摆在同一页上，按歷經术序排。

〔此纸为谁而作〕人令：「为了让航天人、代码人、古文研究者、天体人、数学家，
  同看一贴纸，哪怕我们有错误、有失误，我们摆在台面上。」
  故一术之下并列四层，各取所需，**互不遮掩**：
    〔經〕元史正文全录（一字不改，夾注仍以圆括号存其旧）
    〔原〕逐句 —— 本码於此句所引之原文（带元史行号，机器逐字验过）
    〔式〕该术之数学式 —— **可验**：拿它逐点跑，与本码之输出比（式·验.py）
    〔白〕逐句 —— 地以今语释之（**属後世解释层，机器只验其在否，不验其对否**）
    〔码〕逐句 —— 该句所落之码

〔读者须知·三等不同〕
  〔經〕**可信**：自藏经阁正本逐字取，校记另列。
  〔原〕**可验**：机器逐字比对正本该行，引错、记错行、窜改皆当场现形。
  〔式〕**可验**：不是第二种白话 —— 它是**介乎原文与白话之间、既给外人读得懂
        又能被机器钉死的一层**。每式随机二百点与本码对算，过 1e-12 即红。
  〔白〕**只可参**：地所拟，未经任何外证。读者若与〔經〕对不上，**以〔經〕为准，
        并请指出** —— 本纸之作，正为让外人指得出。
  又：某些码之果**不入输出**，纵然写错亦无从察觉，见 诸率哑者回执.txt。

用法：python3 三行·纸·生.py [py|cpp|c|rust] > 三行对照纸·<版>.md
"""
import re, os, sys

根 = os.path.dirname(os.path.abspath(__file__))
版 = sys.argv[1] if len(sys.argv) > 1 else "rust"
源 = {"py": ["授時歷七章.py"], "cpp": ["授時歷.hpp", "授時歷.cpp"],
      "c": ["授時歷.h", "授時歷.c"], "rust": ["授時歷.rs"]}[版]
标 = {"py": "#", "cpp": "//", "c": "//", "rust": "//"}[版]
后 = {"py": "python", "cpp": "cpp", "c": "c", "rust": "rust"}[版]

术 = []
for l in open(os.path.join(根, "歷經原文.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    c = l.rstrip("\n").split("\t")
    if len(c) > 3 and c[1].isdigit(): 术.append((c[0], int(c[1]), c[2], c[3]))
术.sort(key=lambda x: x[1])

算子 = []
for l in open(os.path.join(根, "歷經·算子.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    c = l.rstrip("\n").split("\t")
    if len(c) >= 6 and c[0].strip(): 算子.append(c[:8] if len(c) >= 8 else c[:6] + ["甲", ""])

造名 = [a[0] for a in 算子 if len(a) >= 7 and a[6] == "丁"]      # 本观所造之子
def 显星(t):
    """纸上之显：本观所造之算子名後加 ＊。**式之源不动，只动其显** ——
       星号若入名，则 `滿去*(…)` 当作乘法，式遂不可跑。"""
    for n in sorted(造名, key=len, reverse=True):
        t = re.sub(r"(?<![一-鿿＊*])" + re.escape(n) + r"(?=\s*\()", n + "＊", t)
    return t

式册 = {}
for l in open(os.path.join(根, "歷經·式.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    c = l.rstrip("\n").split("\t")
    if len(c) >= 3 and c[0].strip().isdigit():
        式册.setdefault(int(c[0]), []).append((c[1], c[2]))

校 = {}
for l in open(os.path.join(根, "歷經校记.tsv"), encoding="utf-8"):
    if l.startswith("#"): continue
    c = l.rstrip("\n").split("\t")
    if len(c) > 2 and c[1].isdigit(): 校.setdefault(int(c[1]), []).append(c[2])

原式 = re.compile(re.escape(标) + r"〔原\s*(?:([^\s:：]+)[:：])?(\d+)〕(.+)$")
白式 = re.compile(re.escape(标) + r"〔白〕(.*)$")
续式 = re.compile(re.escape(标) + r"\s{2,}(\S.*)$")

块 = []          # (书, 号, [原…], [白…], [码…])
for f in 源:
    q = os.path.join(根, f"授时历{版}", f)
    if not os.path.exists(q): continue
    行 = open(q, encoding="utf-8").read().split("\n")
    i = 0
    while i < len(行):
        if not 原式.search(行[i]): i += 1; continue
        # 〔码〕＝ 此块之前，上一块（或空行）之後的码行
        j = i - 1; 码 = []
        while j >= 0 and 行[j].strip() and not 原式.search(行[j]) and not 白式.search(行[j]) \
              and not 续式.search(行[j]):
            码.insert(0, 行[j]); j -= 1
            if len(码) > 8: break
        原, 白, 书, 号 = [], [], None, None
        while i < len(行) and 原式.search(行[i]):
            m = 原式.search(行[i]); 书 = 书 or (m.group(1) or "元史"); 号 = 号 or int(m.group(2))
            原.append(m.group(3).strip()); i += 1
        if i < len(行) and 白式.search(行[i]):
            白.append(白式.search(行[i]).group(1).strip()); i += 1
            while i < len(行):
                c = 续式.search(行[i])
                if not c or 原式.search(行[i]) or 白式.search(行[i]): break
                白.append(c.group(1).strip()); i += 1
        块.append((书, 号, 原, 白, [x for x in 码 if x.strip()]))

归 = {}
for b in 块:
    书, 号 = b[0], b[1]
    if 书 != "元史": 归.setdefault(("他书", 0), []).append(b); continue
    宿 = None
    for 章, 行, 名, _ in 术:
        if 行 <= 号: 宿 = (章, 行, 名)
        else: break
    归.setdefault(宿 or ("諸率", 0, "諸率"), []).append(b)

o = []
o.append("# 三行对照纸 · 授時歷 —— 古文 · 白话 · 码（%s 版）\n" % 版)
o.append(__doc__.split("用法：")[0].split('"""')[-1].strip() + "\n")
o.append(f"> 本纸係 `三行·纸·生.py` 自码与正本合成，**不手写**；改码或改正本而不重生，"
         f"则纸与源相左。今载三行块 **{len(块)}** 处。\n")
o.append("---\n")
if 算子:
    o.append("\n## 〇之一 · 算子 —— **元史自家的词，非本观所造**\n")
    o.append("凡下文之式，皆以此数子搭成。**算子既各合其元史之语，则复式只余「搭得对不对」一问。**\n")
    o.append("改坏一个算子，用到它的式子会一并转红（`式·验.py` 逐点对算）。\n")
    承 = [a for a in 算子 if len(a) < 7 or a[6] != "丁"]
    造 = [a for a in 算子 if len(a) >= 7 and a[6] == "丁"]
    等名 = {"甲": "歷經原词", "乙": "元史他处同义", "丙": "他书之术名"}
    o.append("\n| 算子 | 式 | 元史之语（逐字受验） | 名之所自 |\n|---|---|---|---|\n"
             + "\n".join(f"| `{显星(形)}` | `{显星(式)}` | 元史:{a[3]}「{a[4]}」 | "
                          f"**{等名.get(a[6] if len(a)>=7 else '甲','')}** —— {a[7] if len(a)>=8 else a[5]} |"
                          for a in 承 for 名, 形, 式 in [(a[0], a[1], a[2])]))
    if 造:
        o.append("\n\n### 〇之一之附 · **本观所造之算子** —— 名後加 ＊\n")
        o.append("\n**此数子之「法」皆元史所有，而其「名」係本观所造** —— "
                 "元史于此法无一词，本观不得不名之，乃自造。"
                 "**凡纸上见 ＊ 者，即此类：今日之词，非古人之词。**\n")
        o.append("\n〔何以不径用元史之语为名〕元史之语係一句（如「滿…去之」「同名相從異名相消」），"
                 "不成其为一名；而式中须有一名可唤。**故造名係不得已，非有所改** ——"
                 "所造者止于其名，其法仍是原文。\n")
        o.append("\n| 算子 | 式 | 元史之语（逐字受验） | 何以係本观所造 |\n|---|---|---|---|\n"
                 + "\n".join(f"| `{显星(a[1])}` | `{显星(a[2])}` | 元史:{a[3]}「{a[4]}」 | {a[7] if len(a)>=8 else a[5]} |"
                              for a in 造))
    o.append("\n---\n")

# ── 〇之二 · 骨架 —— 件既拆到最细，此节说它们搭成一个什么东西 ──
#   〔此节全自回执与式册抽出，**不手写**〕改码而不重生此纸，则纸与源相左；
#   骨肉之量之源印另由内查第廿三条盯着。
七門 = [(名, 式) for 行, 名, 式, _变, _码 in
        [(c[0], c[1], c[2], c[3], c[4]) for c in
         ([l.rstrip("\n").split("\t") for l in
           open(os.path.join(根, "歷經·式.tsv"), encoding="utf-8")
           if not l.startswith("#") and len(l.split("\t")) >= 5])]
        if 名.startswith("七門")]
回执 = os.path.join(根, "骨與肉回执.txt")
if os.path.exists(回执):
    纸 = open(回执, encoding="utf-8").read()
    骨数 = re.search(r"\*\*必须实测给定者 (\d+) 个\*\*，其余 (\d+) 个", 纸)
    肉数 = re.search(r"实测表 \*\*(\d+) 张，共 (\d+) 项\*\*", 纸)
    骨列 = re.findall(r"^\s+\d+\.\s+(\S+)\s+([\d,\.]+)\s*$", 纸, re.M)
    表列 = re.findall(r"^\s{5}(\S+)\s+(\d+)\s*$", 纸, re.M)
    不齐 = re.findall(r"^\s+· (.+?) —— (.+)$", 纸, re.M)

    o.append("\n## 〇之二 · 骨架 —— 这些件，搭成一个什么东西\n")
    o.append("〔本节全自回执与式册抽出，**不手写**。〕\n")

    if 七門:
        o.append("\n### 七門 —— 七条链的门，是同一道门\n")
        o.append("元史把同一句话写了**七遍**，只换一对（應，率）：\n")
        o.append("\n```\n距算 ＝ ｜年 − 曆元｜\n"
                 "中積 ＝ 距算 ×（歲實 ∓ ⌊距算 ÷ 消長每⌋）\n"
                 "某歷 ＝ 滿去(中積 ＋ 某應 〔− 閏餘 ／ ＋ 後合分〕, 某率)\n```\n")
        o.append("\n| 门 | 式（逐点与本码对算） |\n|---|---|\n"
                 + "\n".join(f"| {名.replace('七門·','')} | `{显星(式)}` |" for 名, 式 in 七門) + "\n")
        o.append("\n> **此非「挖出来的」，係「读出来的」** —— 元史以同一句话写七遍来载此式；"
                 "本观所为，是看出这七遍是一遍。与「盈初縮末限」之以名载义同类。\n")

    if 骨数 and 肉数:
        o.append(f"\n### 骨與肉 —— 多少是结构，多少是实测\n")
        o.append(f"\n**骨**：三十七率之中，**必须实测给定者 {骨数.group(1)} 个**，"
                 f"其余 {骨数.group(2)} 个由之必然推出 ——\n")
        o.append("\n> " + " · ".join(f"`{k}`" for k, _ in 骨列) + "\n")
        o.append("\n即 **四个周期**（恒星年·朔望月·近点月·交点月）＋ **四个應**（历元之相位）"
                 "＋ 少许形参 —— **此正是一个周期系统之最小描述**。\n")
        o.append(f"\n**肉**：随身之实测表 **{肉数.group(1)} 张，共 {肉数.group(2)} 项** ——\n")
        o.append("\n> " + " · ".join(f"{k} {n}" for k, n in 表列) + "\n")
        o.append("\n**骨甚简，肉甚厚。** 此係「以实测填进一副简架子」之物，"
                 "非「由少数公理推出万象」之物。\n")

    if 不齐:
        o.append(f"\n### 不齐之目 · {len(不齐)} 条 —— **器只列不判**\n")
        o.append("\n| 处 | 其状 |\n|---|---|\n"
                 + "\n".join(f"| {a} | {b} |" for a, b in 不齐) + "\n")

    # 〔中层·术之為子〕自 术之為子回执.txt 抽出，不手写
    子回 = os.path.join(根, "术之為子回执.txt")
    if os.path.exists(子回):
        子纸 = open(子回, encoding="utf-8").read()
        子列 = re.findall(r"^  (\S+)\s+〔(\S+?)〕\s+\*\*(\d+) 术唤之\*\*", 子纸, re.M)
        子数 = re.search(r"兼为零件者 (\d+) 术", 子纸)
        if 子列:
            o.append(f"\n### 术之為子 —— 九十三术之中，**{子数.group(1) if 子数 else len(子列)} 术兼为零件**\n")
            o.append("\n本纸原只分两层（算子 · 术），而实有三层：\n")
            o.append("\n```\n〇之一　算子　　　—— 元史之词，最小之件\n"
                     "中层　　术之為子　—— 本係一术，而为别术所唤\n"
                     "一至七　术　　　　—— 九十三术\n```\n")
            o.append("\n**读者若不知「天正冬至」被七术所唤、「盈縮差」被七术所唤，"
                     "则读到第七章时仍以为每术各自独立；而实则前六章之骨，多半已在其中。**"
                     "又：一子若误，其误不止于一术 —— **此层正是「一处错、多处歪」之所在**。\n")
            o.append("\n| 术 | 章 | 为几术所唤 |\n|---|---|---|\n"
                     + "\n".join(f"| {n} | {z} | **{c}** |" for n, z, c in 子列[:14]))
            if len(子列) > 14: o.append(f"\n\n（以下 {len(子列)-14} 术各为二术所唤，见 `术之為子回执.txt`）\n")
            o.append("\n> 〔此层係读法之产物，非原文之明言〕所数者係**本码之调用**，非元史之文。"
                     "元史不言某术唤某术，其相唤係本观依文义落码时所成 —— "
                     "**与〔白〕同属後世解释层，只是它可由码自数，不由人手填。**\n")

    o.append("\n### 本纸所不能量者 —— 须自承\n")
    o.append("\n「优雅」之为物，**半在结构之简，半在结构管住了多少现象** —— "
             "**後者本纸不量**。故所能说者止于上二数（骨几率、肉几项）与不齐之目；"
             "**这算不算优雅，判归读者。**\n")
    o.append("\n---\n")

序 = sorted(归, key=lambda k: (k[1] if isinstance(k[1], int) else 0))
for k in 序:
    if k[0] == "他书":
        o.append("\n## 附 · 引他书者\n"); 头 = None
    else:
        章, 行, 名 = k
        o.append(f"\n## {名}　〔{章}〕元史:{行}\n")
        头 = next((t for t in 术 if t[1] == 行), None)
        if 头:
            o.append("**〔經〕**（元史正文逐字，夾注仍以圆括号存其旧）\n")
            o.append("```\n" + 头[3] + "\n```\n")
        if 头 and 头[1] in 式册:
            o.append("\n**〔式〕**（可验：与本码逐点对算，见 `式·验.py`）\n")
            for 名, 式 in 式册[头[1]]:
                o.append(f"> `{显星(式)}`　　—— {名}\n")
        for 号2, cs in 校.items():
            if 头 and 头[1] <= 号2 < 头[1] + 60:
                for c in cs: o.append(f"> **〔校记〕**（点校层，非正文）{c}\n")
    for 书, 号, 原, 白, 码 in 归[k]:
        o.append(f"\n**〔原 {书}:{号}〕**　" + "　／　".join(原))
        if 白: o.append("\n**〔白〕**　" + " ".join(白))
        if 码: o.append(f"\n```{后}\n" + "\n".join(码) + "\n```\n")
        else: o.append("\n")
print("\n".join(o))
