# -*- coding: utf-8 -*-
"""三行制之查 —— 逐行核「〔原〕」所引之古文是否确在元史正本之该行。

〔三行制〕一行代码，其下〔原〕引元史原文逐字，再下〔白〕以今语释之。
  //〔原 23356〕置所求距算
  //〔白〕先取距算：所求之年与历元相隔的年数。

〔此器所能验者与所不能验者〕**须分清，此係本器之本分**：
  〔原〕**可机验** —— 逐字比对 藏经阁/房/礼部/元史.md 之该行。引错、记错行、
        後人窜改，皆当场现形。标点係点校层，比对前两侧同去，不以标点作证。
  〔白〕**不可机验** —— 係地所拟之今语，属後世解释层（见 CLAUDE.md 锚点四级），
        永不得反压古文。本器只验其**在否**（有原必有白），不验其**对否**。
        白话之对错，留给读者 —— 这正是三行制之用。

用法：python3 三行·查.py [py|cpp|c|rust ...]     无参则遍查四版
"""
import sys, os, re

本 = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(本)
# 〔一书不够·0920 扩〕〔原〕之锚本只认元史，而本码引明史者不少
#   （如月食定用分之因 4920 即据明史改元史）。彼时那几行**无人机验**，
#   与三行制之本意相违 —— 故容书名：〔原 明史:12625〕，无书名者仍默认元史。
阁 = os.path.join(根, "藏经阁/房/礼部")
_书 = {}
def 书(名="元史"):
    if 名 not in _书:
        q = os.path.join(阁, f"{名}.md")
        _书[名] = open(q, encoding="utf-8").read().split("\n") if os.path.exists(q) else None
    return _书[名]
文 = 书("元史")

源 = {"py":   ["授時歷七章.py"],
      "cpp":  ["授時歷.hpp", "授時歷.cpp"],
      "c":    ["授時歷.h", "授時歷.c"],
      "rust": ["授時歷.rs"]}
标 = {"py": "#", "cpp": "//", "c": "//", "rust": "//"}

点校 = "，、。；：？！「」『』（）()〔〕[]　 *…"

# 〔校注之括·0921 人令所立〕**原字（＊校字）** —— 前为正本之字，括内 ＊ 後为本观之校。
#   〔何以括内加 ＊〕元史正本自用半角括号书夾注（「滿周天分(一推往古…)」），
#   我之校注若亦用光括号，读者分不出**孰为元人之夾注、孰为本观所加**。
#   括内首字是 ＊，则永不相混；而器亦得照此形把**整组**剥去，方能与正本逐字比。
#   （若只剥括号而留其字，则「滿臆（＊億）為度」净得「滿臆億為度」，正本无此文，此闸当场即红。）
校括 = re.compile(r"（\s*＊[^）]*）")
def 净(s):
    return "".join(c for c in 校括.sub("", s) if c not in 点校)

窗 = 12   # 原文硬换行，一术之句可跨数行；越窗即当疑

def 查(路, 前):
    原式 = re.compile(re.escape(前) + r"〔原\s*(?:([^\s:：]+)[:：])?(\d+)〕(.+)$")
    白式 = re.compile(re.escape(前) + r"〔白〕")
    行 = open(路, encoding="utf-8").read().split("\n")
    合, 病 = 0, []
    for i, L in enumerate(行):
        m = 原式.search(L)
        if not m: continue
        名, 号, 引 = (m.group(1) or "元史"), int(m.group(2)), m.group(3).strip()
        海本 = 书(名)
        if 海本 is None:
            病.append(f"{os.path.basename(路)}:{i+1}　〔原 {名}:{号}〕**阁中无此书**")
            continue

        # ①〔白〕须紧随其後（容〔原〕连叠与续行）
        j = i + 1
        while j < len(行) and 原式.search(行[j]): j += 1
        if not (j < len(行) and 白式.search(行[j])):
            病.append(f"{os.path.basename(路)}:{i+1}　〔原 {号}〕**无白话相随**")
            continue

        # ②〔原〕须逐字在正本该行（「…」谓其间有阙，依序求之）
        段 = [净(x) for x in 引.split("…") if 净(x)]
        got = None
        for 宽 in range(1, 窗 + 1):
            海 = 净("".join(海本[号-1 : 号-1+宽]))
            p = 0; ok = True
            for 片 in 段:
                q = 海.find(片, p)
                if q < 0: ok = False; break
                p = q + len(片)
            if ok: got = 宽; break
        if got is None:
            病.append(f"{os.path.basename(路)}:{i+1}　〔原 {名}:{号}〕**正本无此文**：{引[:34]}")
        elif got > 1:
            合 += 1   # 原文硬换行所致，非病，但记其跨行
        else:
            合 += 1
    return 合, 病

# ═══ 白话所引之数，可验 ═══════════════════════════════════════
# 〔收窄前言〕上文谓「〔白〕不可机验」—— 今须收窄一格：
#   **白话之文义不可验，白话所引之数可验**。
#   白话里凡写「某名 ＝ 某数（分／日／度）」者，係直引本码之诸率，
#   读者（数学家、天体人）第一眼必核此数。故拿它对本码之常数，当场比对。
#   〔0920 即栽一次〕手写「朔虚 ＝ 0.46941 日」，实係 0.469407，四舍五入进了白话。
#   数不真则白话虽通亦是伪 —— 此闸专治此病。
# 〔取数须能算式·0920 栽一次〕限分 之定义係 `10000.0 / 12.20` 而非字面量，
#   初版取数器只抓首个数字遂得 10000，反诬白话之 819.67 为误。
#   **取数器比所取之物浅，便会反过来诬告正确的文** —— 故此处容简单算式。
# 〔取数须能解符号·0920 又栽一次〕py 作 `限分 = 日周 / 限數`，右边不以数字起，
#   取数器读不得 —— 而 rust 同处作 `10000.0 / 12.20` 读得。
#   **同一段白话，rust 验得一数而 py 验得零数**，正为「各版验得之数须同」一闸所擒。
#   今容符号：以已知之率逐轮代入，直至无新解。**取数器不可比所取之物浅**（此係第三次）。
率式 = {"py":   re.compile(r"^(\S+?)\s*=\s*([0-9][0-9_.\s+\-*/()]*?)\s*(?:#|$)", re.M),
        "rust": re.compile(r"^pub const (\S+?):[^=]+=\s*([0-9][0-9_.\s+\-*/()]*?);", re.M),
        "cpp":  re.compile(r"constexpr\s+\S+\s+(\S+?)\s*=\s*([0-9][0-9_.\s+\-*/()]*?);"),
        "c":    re.compile(r"^(?:static )?const\s+\S+\s+(\S+?)\s*=\s*([0-9][0-9_.\s+\-*/()]*?);", re.M)}
算式 = re.compile(r"^[0-9_.\s+\-*/()]+$")
# 〔约数之律〕白话中凡引本码之数，**须与本码逐位全同**；
#   若欲取约，**必标其为约**（数後加「…」，或数前冠「约」「≈」），
#   标了则只验其捨入是否正确（末位之半以内）。
#   **不许不标而约** —— 不标之约与写错，读者分不出；分不出即是伪。
引数 = re.compile(r"([\u4e00-\u9fff]{2,4})\s*[＝=]\s*(?:(约|≈)\s*)?"
                  r"([0-9][0-9,._]*)\s*(…|\.\.\.)?\s*(分|日|度)?")

# 〔py 之元组赋值·0920 又栽一次〕py 作 `歲實, 朔實 = 3652425, 295305.93`，
#   单名之式读不得，遂 py 之白话引数验出 **零处而仍报绿** ——
#   **与前次「一回歸年 ＝ …」同病：未验与已验，外观相同。**
#   故 py 另取元组之形；并立下方「各版引数之数须同」一闸，专防此类静默之洞。
元组式 = re.compile(r"^([\u4e00-\u9fff_, ]+?)\s*=\s*([0-9][0-9_.,\s]*?)\s*(?:#|$)", re.M)

# 〔cpp／c 之多词类型与一行多声明·0920 第四次〕
#   `constexpr long long 歲實 = 3652425;` 之类型有二词，
#   `constexpr 分数 轉終分 = 275546, 轉中 = 137773;` 一行两声明 —— 旧式皆读不得。
#   **第四次栽在「取数器比所取之物浅」上**，仍为「各版验得之数须同」一闸所擒。
声明式 = re.compile(r"^\s*(?:static\s+)?(?:constexpr|const)\s+([^;]+);", re.M)
# 〔宏定义·0920 第六次〕c 之 `#define 辰法   10000` —— 非声明，旧式读不得。
#   六形之历：算式 · py 元组 · py 符号式 · 多词类型与多声明 · 整数後缀 L · 宏定义。
#   **六次皆非白话有误，而是验白话之器读不到；六次皆曾「验出零处而报绿」。**
宏式 = re.compile(r"^\s*#\s*define\s+([^\s(]+)\s+([^/\n]+)", re.M)
def 诸率C(版):
    """cpp／c 之率。**取等号前最末一词为名** —— 如此则
    `long long 歲實 = …`（类型二词）与 `分数 轉終分 = …, 轉中 = …`（一行二声明）皆得。"""
    d = {}
    for f in 源[版]:
        q = os.path.join(根, f"授时历{版}", f)
        if not os.path.exists(q): continue
        _t = open(q, encoding="utf-8").read()
        for 名, 值 in 宏式.findall(_t):
            值 = re.sub(r"(?<=[0-9.])[uUlLfF]+\b", "", 值.strip().replace("_", ""))
            if not 算式.match(值): continue
            try: d.setdefault(名, float(eval(值, {"__builtins__": {}}, {})))
            except Exception: pass
        for 串 in 声明式.findall(_t):
            for 片 in 串.split(","):
                if "=" not in 片: continue
                左, 值 = 片.split("=", 1)
                词 = 左.replace("*", " ").replace("&", " ").split("[")[0].split()
                if not 词: continue
                # 〔整数後缀·0920 第五次〕c 作 `const long 歲實 = 3652425L;` ——
                #   末之 L 令求值失败。凡 L／U／F 之後缀皆去之。
                名 = 词[-1]
                值 = re.sub(r"(?<=[0-9.])[uUlLfF]+\b", "", 值.strip().replace("_", ""))
                if not 算式.match(值): continue
                try: d.setdefault(名, float(eval(值, {"__builtins__": {}}, {})))
                except Exception: pass
    return d

def 诸率(版):
    d = {}
    for f in 源[版]:
        q = os.path.join(根, f"授时历{版}", f)
        if not os.path.exists(q): continue
        if 版 == "py":
            for 名s, 值s in 元组式.findall(open(q, encoding="utf-8").read()):
                ns = [x.strip() for x in 名s.split(",") if x.strip()]
                vs = [x.strip() for x in 值s.split(",") if x.strip()]
                if len(ns) != len(vs): continue
                for n, v in zip(ns, vs):
                    try: d.setdefault(n, float(v.replace("_", "")))
                    except ValueError: pass
        for 名, 值 in 率式[版].findall(open(q, encoding="utf-8").read()):
            值 = 值.replace("_", "").strip()
            if not 算式.match(值): continue
            try: d.setdefault(名, float(eval(值, {"__builtins__": {}}, {})))
            except Exception: pass
    if 版 in ("cpp", "c"):
        for k, v in 诸率C(版).items(): d.setdefault(k, v)
    # 符号式（如 py 之 `限分 = 日周 / 限數`）：以已知之率逐轮代入，直至无新解
    符式 = {"py":   re.compile(r"^([\u4e00-\u9fff_][\u4e00-\u9fff_0-9]*)\s*=\s*([^#\n=]+?)\s*(?:#|$)", re.M),
            "rust": re.compile(r"^pub const ([^\s:]+):[^=]+=\s*([^;]+);", re.M),
            "cpp":  re.compile(r"constexpr\s+\S+\s+([^\s=]+)\s*=\s*([^;]+);"),
            "c":    re.compile(r"^(?:static )?const\s+\S+\s+([^\s=]+)\s*=\s*([^;]+);", re.M)}
    候 = []
    for f in 源[版]:
        q = os.path.join(根, f"授时历{版}", f)
        if os.path.exists(q):
            候 += 符式[版].findall(open(q, encoding="utf-8").read())
    for _ in range(6):
        动 = False
        for 名, 式 in 候:
            if 名 in d: continue
            e = 式.replace("_", "").replace("as f64", "").replace("(", " ( ").replace(")", " ) ")
            词 = re.findall(r"[\u4e00-\u9fff_][\u4e00-\u9fff_0-9]*", e)
            if not 词 or any(w not in d for w in 词): continue
            for w in sorted(set(词), key=len, reverse=True): e = e.replace(w, repr(d[w]))
            if not re.match(r"^[0-9eE_.\s+\-*/()]+$", e): continue
            try: d[名] = float(eval(e, {"__builtins__": {}}, {})); 动 = True
            except Exception: pass
        if not 动: break
    return d

def 验数(版, 条):
    率 = 诸率(版); 病 = []; n = 0
    for 号, 原, 白 in 条:
        for 名, 约前, 数, 约後, 单 in 引数.findall(白):
            if 名 not in 率: continue
            实 = 率[名]; 数 = 数.replace(",", "").replace("_", "")
            称 = float(数); 标约 = bool(约前 or 约後)
            候 = [实] + ([实 / 10000.0] if 单 == "日" else [])
            n += 1
            小 = len(数.split(".")[1]) if "." in 数 else 0
            容 = (0.5 * 10 ** -小) if 标约 else 0.0
            if not any(abs(称 - c) <= max(容, abs(c) * 1e-12, 5e-13) for c in 候):
                何 = "捨入亦不合" if 标约 else "**不合，且未标为约**"
                病.append(f"{版}〔原 {号}〕白话称「{名} ＝ {约前}{数}{约後}{单 or ''}」{何}"
                          f"，本码 {名} ＝ {实:g}（分）")
    return n, 病

# ═══ 四版同文之闸 ══════════════════════════════════════════════
# 〔何以立此闸〕古文与白话四版共用，**唯码行不同**。手铺四版，必生「甲改了乙没跟」
#   —— 此係本观三轮内修所见之常病，且对拍照不出（对拍只比输出，不比注）。
#   故立此闸：同一元史行号所系之〔原〕与〔白〕，四版须逐字全同；某版缺之亦记。
def 采(路, 前):
    原式 = re.compile(re.escape(前) + r"〔原\s*(?:([^\s:：]+)[:：])?(\d+)〕(.+)$")
    白式 = re.compile(re.escape(前) + r"〔白〕(.*)$")
    # 〔约定·三行块以空行收尾〕〔白〕之续行係缩进之注行，空行即止。
    #   〔0920 栽一次〕镜入 py 时块紧挨其原有之注，续行遂把无关之〔勘〕注一并吞了，
    #   四版同文之闸当场报「白话不一」—— **闸没错，是摆放之法未立**。故立此约定。
    续式 = re.compile(re.escape(前) + r"\s{2,}(\S.*)$")
    行 = open(路, encoding="utf-8").read().split("\n")
    出, i = [], 0
    while i < len(行):
        m = 原式.search(行[i])
        if not m: i += 1; continue
        号, 原 = f"{m.group(1) or '元史'}:{m.group(2)}", m.group(3).strip()
        i += 1
        while i < len(行) and 原式.search(行[i]): i += 1   # 一码多原
        白 = []
        if i < len(行) and 白式.search(行[i]):
            白.append(白式.search(行[i]).group(1).strip()); i += 1
            while i < len(行):
                c = 续式.search(行[i])
                if not c or 原式.search(行[i]) or 白式.search(行[i]): break
                白.append(c.group(1).strip()); i += 1
        出.append((号, 原, " ".join(白)))
    return 出

def 同文(版列):
    册 = {}
    for 版 in 版列:
        for f in 源[版]:
            q = os.path.join(根, f"授时历{版}", f)
            if os.path.exists(q):
                for 号, 原, 白 in 采(q, 标[版]):
                    册.setdefault((号, 净(原)), {})[版] = (原, 白)
    # 〔缺与不一，两事不可混〕
    #   **不一** ＝ 四版白话相左 —— 係**病**：甲改了乙没跟，正是本闸所为而立。
    #   **未镜** ＝ 某版尚无此条 —— 係**进度**，非病。铺设之期全程如此，
    #     若以未镜为病，则通期长红，红遂失其义（狼来了）。故只计数，不判败。
    病, 未镜 = [], []
    for (号, _), d in sorted(册.items()):
        缺 = [v for v in 版列 if v not in d]
        文 = {v: x[1] for v, x in d.items()}
        if len(set(文.values())) > 1:
            病.append(f"〔原 {号}〕**四版白话不一**：" +
                      "｜".join(f"{v}「{t[:22]}」" for v, t in sorted(文.items())))
        elif 缺:
            未镜.append(f"〔原 {号}〕未镜于 {'／'.join(缺)}：{list(d.values())[0][0][:26]}")
    return len(册), 病, 未镜

版列 = sys.argv[1:] or ["py", "cpp", "c", "rust"]
总病 = []
print("三行·查 ── 〔原〕逐字对元史正本，〔白〕只验在否")
for 版 in 版列:
    c = p = 0; bs = []
    for f in 源[版]:
        q = os.path.join(根, f"授时历{版}", f)
        if not os.path.exists(q): continue
        a, b = 查(q, 标[版]); c += a; bs += b
    总病 += bs
    print(f"  {版:5} 三行 {c:3} 处　{'✅ 皆合正本' if not bs else f'❗{len(bs)}'}")
# 白话所引之数
_dn, _db = 0, []
for 版 in 版列:
    for f in 源[版]:
        q = os.path.join(根, f"授时历{版}", f)
        if os.path.exists(q):
            a_, b_ = 验数(版, 采(q, 标[版])); _dn += a_; _db += b_
总病 += _db
print(f"  白话引数 {_dn:3} 处　{'✅ 皆合本码诸率' if not _db else f'❗{len(_db)}'}")

# 〔闸·各版引数之数须同〕白话四版逐字相同，故其中可验之数亦应一样多。
#   某版验得少，**不是那版的白话干净，是那版的取数器没读到** ——
#   静默之洞与已验，外观全同，此闸专断其别。
#   〔须按共有之块逐块比，不可按总数比〕铺设之期各版块数不等，比总数必误报（0920 即误报一次）。
_块数 = {}
for 版 in 版列:
    _率 = 诸率(版)
    for f in 源[版]:
        _q = os.path.join(根, f"授时历{版}", f)
        if not os.path.exists(_q): continue
        for 号, 原, 白 in 采(_q, 标[版]):
            _n = sum(1 for 名, _a, _b, _c, _d in 引数.findall(白) if 名 in _率)
            _块数.setdefault((号, 净(原)), {})[版] = _n
_洞 = [f"〔原 {k[0]}〕各版验得之数不等（" + "　".join(f"{v}={n}" for v, n in sorted(d.items()))
       + "）—— **白话同文而验数不同，必是某版取数器有洞**"
       for k, d in sorted(_块数.items()) if len(d) > 1 and len(set(d.values())) > 1]
总病 += _洞
if _洞: print(f"  ❗ 取数器有洞 {len(_洞)} 处")

if len(版列) > 1:
    n, bs, 未 = 同文(版列)
    总病 += bs
    # 〔进度之显·须逐版列数〕只报「已齐／待镜」则铺设全程皆「已齐 0」，读不出进展。
    册2 = {}
    for 版 in 版列:
        for f in 源[版]:
            _q = os.path.join(根, f"授时历{版}", f)
            if os.path.exists(_q): 册2[版] = 册2.get(版, 0) + len(采(_q, 标[版]))
    print(f"  四版同文 {n:3} 块　" + "　".join(f"{v} {册2.get(v,0)}" for v in 版列)
          + f"　{'✅ 凡二版以上共有者逐字同' if not bs else f'❗不一 {len(bs)}'}")
for b in 总病: print("   ", b)
sys.exit(1 if 总病 else 0)
