# -*- coding: utf-8 -*-
"""生歷經九十三术之目 —— 术名逐字取自正本，落码之状由器查 rust 源码。

用法：python3 術目·生.py            → 印其文（供核）
      python3 術目·生.py --插rust    → 径插入 授时历rust/授時歷.rs 头部（幂等：有则换，无则立）

〔何以立此器〕0920 之训：凡纸上之数，能算的一律不写死。
  「八十六术」曾手抄入十五处而无一处跟着源改；此目若手打，明日即是第十六处。
"""
import re, sys, os
根 = os.path.dirname(os.path.abspath(__file__))
正本 = os.path.join(根, "藏经阁/房/礼部/元史.md")
对照 = os.path.join(根, "歷經·术码对照.tsv")
rs   = os.path.join(根, "授时历rust/授時歷.rs")

术头 = re.compile(r'^(推|求)[^\s，。]{2,24}$')
章界 = [("步氣朔第一", 23336), ("步發斂第二", 23378), ("步日躔第三", 23443),
        ("步月離第四", 23670), ("步中星第五", 23847), ("步交會第六", 23893),
        ("步五星第七", 24015), ("〔終〕", 24300)]
考界 = 24290                       # 此後係卷末考證，點校層，非元史正文

def 章之(n):
    for i in range(len(章界) - 1):
        if 章界[i][1] <= n < 章界[i + 1][1]: return 章界[i][0]

def 取术():
    """自正本数术。以「推／求」起首之独立行為候，去二类：
       ① 次行亦為术头者 —— 係上术术文之续行（如 23624）
       ② 考界之後者 —— 係卷末考證之校记标题（如 24296）"""
    L = open(正本, encoding="utf-8").read().split("\n")
    出, 候 = [], 0
    for n in range(章界[0][1] - 1, 章界[-1][1]):
        s = L[n].strip()
        if not 术头.match(s): continue
        候 += 1
        if n + 1 < len(L) and 术头.match(L[n + 1].strip()): continue
        if n + 1 >= 考界: continue
        出.append((n + 1, 章之(n + 1), s))
    return 出, 候

def 取状():
    d = {}
    for l in open(对照, encoding="utf-8"):
        if l.startswith("#"): continue
        f = l.rstrip("\n").split("\t")
        if len(f) > 4 and f[2].strip():
            d.setdefault((f[1].strip(), f[2].strip()), []).append((f[3].strip(), f[4].strip()))
    return d

_源 = None
def 有此函(码):
    """真去 rust 源里查其函 —— 不信纸，信码。
       码列可含「／」分隔之数名（有其一即谓有），亦可带〔…〕之注，去之。"""
    global _源
    if _源 is None: _源 = open(rs, encoding="utf-8").read()
    for 名 in 码.split("／"):
        名 = 名.split("〔")[0].strip()
        if 名 and re.search(r"^pub fn " + re.escape(名) + r"\s*[(<]", _源, re.M):
            return True
    return False

# ═══ 倚之深 —— 自 rust 源实算，不手定 ═══════════════════════════
def 取块():
    """取 rust 中各 pub fn 之全体（以花括号计深定其末）。"""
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
            块[m.group(1)] = "\n".join(L[i:j + 1]); i = j + 1
        else: i += 1
    return 块

def 倚(术码):
    """术倚术之图、其深、其被倚之数。

       〔0920 人问「你看看你做对了没」而查出之漏〕初版只数**术直接唤术**，
       而 rust 中尚有二十九个**助**（非术之辅函）。若某术唤一助、助中又唤他术，
       此倚即被漏掉 —— 实查得二处：
         四正加時黃道日度 → 〔经助〕→ 冬至赤道日度
         定合定積定星     → 〔经助〕→ 盈縮差
       故今**以助为通路穿之**：自一术出发，遇术则记，遇助则继续穿，直至穷尽。
       深 ＝ 0 谓不倚他术（只吃常数与数表）；深 n 谓其所倚之最长链为 n。
       遇环则以 0 断之（今无环）。"""
    块 = 取块(); 全 = set(块)
    有 = {f for f in 术码 if f in 块}; 助 = 全 - 有
    唤 = {f: {g for g in 全 if g != f and
              re.search(r"(?<![一-鿿\w])" + re.escape(g) + r"\s*[(:]", 块[f])} for f in 全}
    def 及术(f):
        见, 待, 走 = set(), list(唤[f]), set()
        while 待:
            g = 待.pop()
            if g in 走: continue
            走.add(g)
            if g in 有: 见.add(g)
            else: 待 += list(唤[g])          # 助 —— 穿之
        return 见
    图 = {f: 及术(f) for f in 有}
    memo = {}
    def 深(f, 路=frozenset()):
        if f in memo: return memo[f]
        if f in 路: return 0
        d = max([深(g, 路 | {f}) + 1 for g in 图[f]], default=0)
        memo[f] = d; return d
    被 = {}
    for f in 有:
        for g in 图[f]: 被[g] = 被.get(g, 0) + 1
    return {f: 深(f) for f in 有}, 被, 图

def 参之(块, f):
    """自签名实读其参 —— 非启发，签名即是。返其「料」（年／勘／星／n 之外者）。"""
    t = 块.get(f, "")
    k = t.find("(")
    if k < 0: return None
    d = 0; a = None; 内 = ""
    for i in range(k, len(t)):
        if t[i] == "(":
            d += 1
            if d == 1: a = i + 1
        elif t[i] == ")":
            d -= 1
            if d == 0: 内 = t[a:i]; break
    出 = []; d = 0; cur = ""
    for c in 内:
        if c in "(<[": d += 1
        elif c in ")>]": d -= 1
        if c == "," and d == 0: 出.append(cur); cur = ""
        else: cur += c
    if cur.strip(): 出.append(cur)
    名 = [x.split(":")[0].strip() for x in 出 if x.strip()]
    return [n for n in 名 if n not in ("年", "k", "勘", "n", "星")]

def 宽(s):
    return sum(2 if ord(c) > 0x2E7F else 1 for c in s)

def 生():
    术, 候 = 取术(); 状 = 取状(); 用 = {}
    章号 = dict(zip([c for c, _ in 章界[:-1]], "一二三四五六七"))
    # 先定各术之码名与档
    条 = []
    for n, c, s in 术:
        k = (c, s); v = 状.get(k, []); i = 用.get(k, 0); 用[k] = i + 1
        码, 含于 = v[i] if i < len(v) else (v[0] if v else ("", ""))
        if 码 and 有此函(码):   档, 落 = "專", 码
        elif 含于:              档, 落 = "含", 含于
        else:                   档, 落 = "闕", ""
        条.append({"行": n, "章": c, "名": s, "档": 档, "落": 落,
                   "函": (落.split("／")[0].split("〔")[0].strip() if 档 == "專" else
                          含于.split("〔")[0].strip())})
    深表, 被表, 图 = 倚({e["函"] for e in 条})
    _块 = 取块()
    for e in 条:
        e["深"] = 深表.get(e["函"], 0)
        e["被"] = 被表.get(e["函"], 0)
        _料 = 参之(_块, e["函"])
        e["料"] = _料 if _料 is not None else []
        e["有函"] = _料 is not None          # 落于數表者（如 段目）无签名，不入函之计
        e["自足"] = (_料 is not None and not _料)
    深大 = max(e["深"] for e in 条)
    汉 = "〇一二三四五六七八九十"
    函深 = {e["函"]: e["深"] for e in 条}
    函行 = {}
    for e in 条: 函行.setdefault(e["函"], e["行"])
    def 唤之(f):
        return sorted(图.get(f, ()), key=lambda g: (函深.get(g, 0), 函行.get(g, 0)))

    行 = []; 加 = 行.append
    加("//  ╔══════════════════════════════════════════════════════════════════════╗")
    加(f"//  ║  歷經 {len(术)} 术 · 唤之依賴鏈 —— **上層基礎，下層深奧**                  ║")
    加("//  ╚══════════════════════════════════════════════════════════════════════╝")
    加("//")
    加("//  〔此目何用〕**看一個深术怎麼層層展開**：一术展為數术，數术又各展為數术。")
    加("//    故自最小之术起，層層疊深而下 —— 上層留基礎，下層留深奧。")
    加("//    每术之後書其**所唤之术**；順其名往上翻，即見其展開之全。")
    加("//    末附**最深之鏈**數條，畫成樹形，一眼可見其疊法。")
    加("//")
    加("//  〔此目不動码之一字〕**码之序依元史**（外人拿《元史·曆志》逐句比码）；")
    加("//    **此目之序依唤之深**（讀之不遇未曾交代之物）。二序分立，此目只是一段注。")
    加("//")
    加("//  〔須知其限·0920 人問「很松散哟」而查明〕**此目量的是「唤」，不是「倚」**。")
    加("//    元史之术多作「**置**某某，以某某乘之」—— 那個「某某」係上一术算好、")
    加("//    **由唤者遞入**者；此等依倚走**参数**不走调用，唤之图照不出。")
    _函 = {}
    for e in 条:
        if e["有函"]: _函.setdefault(e["函"], e["自足"])
    _零自 = sum(1 for e in 条 if e["深"] == 0 and e["自足"])
    加(f"//    故層〇之术並非皆「基礎」：其中**真自足者只 {_零自}**（签名只取 年／勘／星），")
    加("//    餘者皆須他处之数遞入 —— 每行末之「料」欄即此（自签名实读，非启发）。")
    加(f"//    以函计（去重 {len(_函)} 函）：**自足 {sum(1 for v in _函.values() if v)} · "
      f"受料 {sum(1 for v in _函.values() if not v)}**。")
    加("//    欲得真圖，須先立「量之名録」（某量係某术所産）——")
    加("//    **此録未做，今闕之，不假充。**")
    加("//")
    加(f"//  〔{len(术)} 之所自〕正本 藏经阁/房/礼部/元史.md 行 {章界[0][1]}-{章界[-1][1]} 內，")
    加(f"//    以「推／求」起首之獨立行凡 {候}，去二條得 {len(术)}：23624 係上术术文之**續行**")
    加("//    （其判在次行亦为术头）· 24296 在**卷末考證**，係點校層非正文。")
    加("//    「求盈縮差」正本**兩見**（步日躔第三 · 步五星第七），係二术非重複。")
    加("//")
    加("//  〔各欄〕元史行 · 术名 · 〔章〕函名 · ←唤（其所唤之术，已按層淺深排）· 料 · 被幾术所唤")
    加("//    狀與料與唤皆不由人判，由器查 授時歷.rs 之源。**闕**＝未落码（今零）。")
    for d in range(深大 + 1):
        xs = sorted([e for e in 条 if e["深"] == d], key=lambda e: (not e["自足"], e["行"]))
        if not xs: continue
        说 = ("其码不唤他术 —— 最小之术，展無可展" if d == 0 else
              f"其码唤層{汉[d-1]}以下之术 —— 展開之鏈 {d} 節")
        加("//")
        加(f"//  ══ 層{汉[d]} · {说}　（{len(xs)} 术）" + "═" * max(2, 44 - 宽(说)))
        for e in xs:
            落 = e["落"] if e["档"] == "專" else ("→" + e["落"] if e["档"] == "含" else "闕")
            唤 = 唤之(e["函"])
            主 = f"←唤 {'·'.join(唤)}" if 唤 else ("自足" if e["自足"] else
                 "料←" + "·".join(e["料"][:3]) + ("…" if len(e["料"]) > 3 else ""))
            尾 = ""
            if 唤 and not e["自足"]:
                尾 = "　料←" + "·".join(e["料"][:2]) + ("…" if len(e["料"]) > 2 else "")
            if e["被"]: 尾 += f"　·被 {e['被']} 术所唤"
            加(f"//  {e['行']}  {e['名']}" + " " * max(1, 44 - 宽(e['名'])) +
               f"〔{章号[e['章']]}〕{落}" + " " * max(1, 26 - 宽(落)) + 主 + 尾)
    # ── 最深之链，画成树 ──
    加("//")
    加("//  ══ 最深之鏈 · 樹形 " + "═" * 52)
    加("//    〔讀法〕每縮一級即深一層；同一术再現者只書其名，不復展（免其冗）。")
    见全 = set()
    def 树(f, 前, 深级, 出):
        for i, g in enumerate(唤之(f)):
            末 = (i == len(唤之(f)) - 1)
            枝 = "└─ " if 末 else "├─ "
            if g in 见全 and 唤之(g):
                出.append(f"//  {前}{枝}{g}  〔已見於上，不復展〕")
            else:
                见全.add(g)
                出.append(f"//  {前}{枝}{g}")
                树(g, 前 + ("   " if 末 else "│  "), 深级 + 1, 出)
    顶 = sorted([e for e in 条 if e["深"] >= 3], key=lambda e: (-e["深"], e["行"]))
    画过 = {}
    for e in 顶:
        if e["函"] in 画过:                      # 同宿主之术，其树同，不复画
            画过[e["函"]].append(e); continue
        画过[e["函"]] = [e]
    for f, es in 画过.items():
        e = es[0]
        加("//")
        题 = "　".join(f"{x['名']}〔元史:{x['行']}〕" for x in es)
        加(f"//  {题}　·層{汉[e['深']]}" +
          (f"　**此 {len(es)} 术同落于 `{f}` 一函，其展開同，故只畫一遍**" if len(es) > 1 else ""))
        见全 = {e["函"]}
        出 = []; 树(e["函"], "  ", 0, 出); 行.extend(出)
    计 = {}
    for e in 条: 计[e["档"]] = 计.get(e["档"], 0) + 1
    加("//")
    加(f"//  ── 計：{len(术)} 术 · 專函 {计.get('專',0)} · 含於他函 {计.get('含',0)} · "
      f"**闕 {计.get('闕',0)}** · 唤之鏈凡 {深大+1} 層 " + "─" * 10)
    加(f"//     被他术所唤者 {sum(1 for e in 条 if e['被'])} 术；無人唤者 "
      f"{sum(1 for e in 条 if not e['被'])} 术（此係對外之口）。")
    加(f"//     以术计：自足 {sum(1 for e in 条 if e['自足'])} · 受料 {sum(1 for e in 条 if not e['自足'])}"
      f"；以函计：自足 {sum(1 for v in _函.values() if v)} · 受料 {sum(1 for v in _函.values() if not v)}。")
    加("//     （受料者之依倚走参数，唤之图照不出 —— 見上〔須知其限〕。)")
    加("//")
    加("//  〔此目由 術目·生.py 所生，勿手改〕術名逐字取自正本，落码之狀·唤·料皆由器查源。")
    加("//    改码之後重跑 `python3 術目·生.py --插rust` 即可，其判不隨手而動。")
    return "\n".join(l.rstrip() for l in 行)

文 = 生()
if "--插rust" in sys.argv:
    s = open(rs, encoding="utf-8").read()
    头 = "//  ╔══════════════════════════════════════════════════════════════════════╗"
    尾 = "//    改码之後重跑 `python3 術目·生.py --插rust` 即可，其判不隨手而動。"
    if 头 in s:                                    # 已有 → 换之
        a = s.index(头); b = s.index(尾) + len(尾)
        s = s[:a] + 文 + s[b:]
    else:                                          # 未有 → 立於属性之後
        m = re.search(r"^#!\[allow[\s\S]*?\]\n", s, re.M)
        s = s[:m.end()] + "\n" + 文 + "\n" + s[m.end():]
    open(rs, "w", encoding="utf-8").write(s)
    print(f"  ✅ 已插入 {rs}")
else:
    print(文)
