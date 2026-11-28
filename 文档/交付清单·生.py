# -*- coding: utf-8 -*-
"""交付清单之生 —— **逐术一行，横列五格；哪格空了，一眼看见。**

〔缘起·人裁〕「写一个交付版的结构清单，第零章是啥，後面是啥…能够罗列清楚清晰，
  不然真就搞乱了，啥地方有了啥地方没有。」

〔此清单之骨·五格〕一术之下，本观所许之物凡五：
    〔經〕元史正文　〔式〕数学式　〔原〕所引之原文（三行块）　〔白〕今语　〔码〕四版之码
  **五格皆自各自之源自数，不手填** —— 手填之清单，与实物迟早对不上。

〔此器所不能判者〕它只判「有没有」，**不判「对不对」**。
  某术五格皆满而其读法仍可误 —— 那须看〔式〕之验（式·验.py）、
  〔原〕之验（三行·查.py）与四版对拍。**清单是账，不是证。**

用法：python3 交付清单·生.py > 交付清单.md
"""
import sys, re, os, sys, collections

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def 读(f): return open(os.path.join(根, "歷經", f), encoding="utf-8").read()
def 行之(f):
    出 = []
    for l in 读(f).split("\n"):
        if l.startswith("#") or not l.strip(): continue
        出.append(l.split("\t"))
    return 出

# ── 源 ──
术 = [(c[0], int(c[1]), c[2], c[3]) for c in 行之("歷經原文.tsv") if len(c) > 3 and c[1].isdigit()]
式行 = collections.Counter(c[0] for c in 行之("歷經·式.tsv") if c and c[0].strip().isdigit())
校行 = collections.Counter(c[1] for c in 行之("歷經校记.tsv") if len(c) > 2 and c[1].isdigit())
对照 = {c[2]: (c[3].strip(), c[4].strip() if len(c) > 4 else "")
        for c in 行之("歷經·术码对照.tsv") if len(c) > 4}

版件 = {"py": ["授時歷七章.py"], "cpp": ["授時歷.hpp", "授時歷.cpp"],
        "c": ["授時歷.h", "授時歷.c"], "rust": ["授時歷.rs"]}
标 = {"py": "#", "cpp": "//", "c": "//", "rust": "//"}
块 = collections.defaultdict(lambda: collections.Counter())      # 版 → 行 → 块数
源 = {}
for v, fs in 版件.items():
    t = ""
    for f in fs:
        q = os.path.join(根, f"授时历{v}", f)
        if os.path.exists(q): t += open(q, encoding="utf-8").read() + "\n"
    源[v] = t
    for m in re.finditer(re.escape(标[v]) + r"〔原\s*(?:[^\s:：]+[:：])?(\d+)〕", t):
        块[v][m.group(1)] += 1

def 码状(名):
    """某术之码，四版各有否。「全」＝有其专函；「含」＝含于他函；「阙」＝皆无。"""
    if 名 not in 对照: return "—"
    码, 含 = 对照[名]
    出 = []
    for v in ("py", "cpp", "c", "rust"):
        式 = {"py": r"^def {}\(", "rust": r"^pub fn {}\(", "cpp": r"\b{}\s*\(", "c": r"\b{}\s*\("}[v]
        有 = any(re.search(式.format(re.escape(n.split("〔")[0].strip())), 源[v], re.M)
                 for n in 码.split("／") if n.split("〔")[0].strip())
        出.append("全" if 有 else ("含" if 含 else "阙"))
    return "".join(出)

# ── 卷之序 ──
卷 = [
 ("〇之一", "算子", "最小之件。元史之词者列其所自；**本观所造者名後加 ＊**，另立〈〇之一之附〉。"),
 ("〇之二", "骨架", "七門（七链一门）· 骨與肉（骨几率肉几表）· **术之為子**（几术兼为零件）· 不齐之目 · 本纸不能量者。"),
 ("一", "步氣朔第一", ""), ("二", "步發斂第二", ""), ("三", "步日躔第三", ""),
 ("四", "步月離第四", ""), ("五", "步中星第五", ""), ("六", "步交會第六", ""),
 ("七", "步五星第七", ""),
]

if __name__ == "__main__":
    o = []
    o.append("# 交付清单 · 授時歷望天支 —— **逐术一行，五格俱在否，一眼看见**\n")
    o.append("> 本清单係 `交付清单·生.py` **自各源自数而成，不手填** —— "
             "手填之清单，与实物迟早对不上。\n")
    o.append("> **此清单只判「有没有」，不判「对不对」。** 某术五格皆满而其读法仍可误 —— "
             "那须看〔式〕之验（`式·验.py`）、〔原〕之验（`三行·查.py`）与四版对拍。"
             "**清单是账，不是证。**\n")

    o.append("\n## 一 · 卷之序\n")
    o.append("\n| 卷 | 名 | 内 |\n|---|---|---|")
    for a, b, c in 卷:
        n = len([x for x in 术 if x[0] == b])
        o.append(f"| {a} | {b} | {c if c else f'{n} 术'} |")

    o.append("\n\n## 二 · 逐术之账 —— 五格\n")
    o.append("\n〔格之义〕**經**＝元史正文（凡术皆有）· **式**＝数学式几条 · "
             "**原**＝三行块几处（py／cpp／c／rust 各数）· **白**＝随〔原〕而有 · "
             "**码**＝四版之状（全＝有专函，含＝含于他函，阙＝无）· **校**＝点校层校记几条\n")
    章计 = collections.OrderedDict()
    for 章, 行, 名, 文 in 术:
        章计.setdefault(章, []).append((行, 名, 文))
    for 章, xs in 章计.items():
        满 = sum(1 for 行, 名, _ in xs if 式行.get(str(行), 0) and 块["rust"].get(str(行), 0))
        o.append(f"\n### {章} —— {len(xs)} 术　〔式 {sum(1 for 行,_,_ in xs if 式行.get(str(行),0))}／{len(xs)}"
                 f"　三行 {sum(1 for 行,_,_ in xs if 块['rust'].get(str(行),0))}／{len(xs)}〕\n")
        o.append("\n| 元史行 | 术名 | 式 | 原（py/cpp/c/rust） | 码 | 校 |\n|---|---|---|---|---|---|")
        for 行, 名, _ in xs:
            s = str(行)
            f = 式行.get(s, 0)
            b = "/".join(str(块[v].get(s, 0)) for v in ("py", "cpp", "c", "rust"))
            无块 = all(块[v].get(s, 0) == 0 for v in ("py", "cpp", "c", "rust"))
            o.append(f"| {行} | {名} | {'**'+str(f)+'**' if f else '—'} | "
                     f"{'—' if 无块 else b} | {码状(名)} | {校行.get(s,0) or '—'} |")

    o.append("\n\n## 三 · 总账\n")
    全式 = sum(1 for 章, 行, 名, _ in 术 if 式行.get(str(行), 0))
    全块 = sum(1 for 章, 行, 名, _ in 术 if any(块[v].get(str(行), 0) for v in 版件))
    o.append(f"\n| | 数 |\n|---|---|")
    o.append(f"| 歷經之术 | **{len(术)}** |")
    o.append(f"| 有〔式〕者 | **{全式}／{len(术)}** |")
    o.append(f"| 有〔原〕〔白〕三行块者 | **{全块}／{len(术)}** |")
    o.append(f"| 式之总数 | **{sum(式行.values())}** |")
    o.append(f"| 三行块（四版各） | " + "　".join(f"{v} {sum(块[v].values())}" for v in 版件) + " |")
    o.append(f"| 点校层校记 | {sum(校行.values())} |")
    # 〔0921〕〔原〕一层之校括「原字（＊校字）」—— 本观所加之校，与上条（点校层校记）非一物：
    #   彼係正本点校之记，此係**本观读正本而出之校**。二者分列，勿混。
    import subprocess as _sp
    _r = _sp.run([sys.executable, os.path.join(根, "歷經", "校字·查.py")], capture_output=True, cwd=根)
    _m = re.search(r"校凡 \*\*(\d+)\*\*", _r.stdout.decode("utf-8", "replace"))
    if _m: o.append(f"| **〔原〕之校括**（原字（＊校字）·本观所出） | {_m.group(1)} |")

    缺式 = [(章, 行, 名) for 章, 行, 名, _ in 术 if not 式行.get(str(行), 0)]
    缺块 = [(章, 行, 名) for 章, 行, 名, _ in 术 if not any(块[v].get(str(行), 0) for v in 版件)]
    真缺 = [(章, 名) for 章, 行, 名 in 缺块 if 码状(名).startswith("全")]
    他挂 = [(章, 名) for 章, 行, 名 in 缺块 if 码状(名).startswith("含")]
    o.append("\n\n### 尚缺者 —— **须分真缺与他挂，不可混为一谈**\n")
    o.append(f"\n**无〔式〕者 {len(缺式)} 术**" + ("：" + "·".join(n for _, _, n in 缺式) if 缺式 else " —— 无"))
    o.append(f"\n\n**无三行块而其码含于他函者 {len(他挂)} 术** —— "
             "**非缺**：三行係「一句一注」，其块挂於码之所在；"
             "如「求弦望及次朔」之码含于 `定朔()`，则其块在彼处。\n")
    if 他挂: o.append("\n> " + "·".join(n for _, n in 他挂) + "\n")
    o.append(f"\n**无三行块而其码自有专函者 {len(真缺)} 术 —— 此係真缺**：\n")
    o.append("\n> 本观曾称「七章之骨皆已有三行」—— **其言止于「骨」，非全部九十三术**。"
             "今账列之：**有专函而其句未注者 %d 术。**\n" % len(真缺))
    _章 = collections.OrderedDict()
    for 章, 名 in 真缺: _章.setdefault(章, []).append(名)
    o.append("\n| 章 | 数 | 术 |\n|---|---|---|")
    for 章, ns in _章.items():
        o.append(f"| {章} | **{len(ns)}** | {'·'.join(ns)} |")
    print("\n".join(o))
