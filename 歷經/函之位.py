# -*- coding: utf-8 -*-
"""函之位 —— 四版共用之「某函在哪一行、注用什么记号、注该插在哪」。

〔何以立此器·0921 镜像迁徙〕
  逐函之〔經〕〔式〕，其**文**出自 TSV，**语言无关**；所异者只三事：
    ① 注之记号（rust/cpp/c 用 `//`，py 用 `#`）
    ② 函之形（`pub fn` ／ `def` ／ `inline 型 名(` ／ `型 名(`）
    ③ 注之落处（rust 落函身之首；余三版落函之上）
  旧日 經·插.py 与 式·插.py 各自把 `^pub fn ` 写死在正则里，故只能插 rust。
  今把这三事抽出来一处定之 —— **改一处，四版同改**。

〔何以 py 之注不落函身之首〕py 之函首係 docstring；注若插在 def 之下、
  docstring 之上，则 docstring 不复为 `__doc__`（其位一移即成普通字串）。
  **此非美丑之择，是语法所迫。**故 py 之〔經〕〔式〕落 def 之上、顶格。
  cpp/c 从之 —— 其定义之行本在顶格，注落其上，读者一眼见术文而後见码。

〔何以 rust 独落函身之内〕rust 本已如此（40 函之〔經〕、227 处〔式〕皆在身内），
  改之则四千九百行尽动。**留痕之尺度係「改必留痕，痕不必全尸」**——
  为齐整而翻搅一版既成之文，所留之痕反掩了真改之处。故 rust 不动。

〔立此器之日，三漏一病当场现形〕
  ① **返型独占一行者**（cpp 十五函·c 三函）：返型长，名遂顶格独立成行。
     旧式求「返型 ＋ 名」同在一行，故尽漏。**漏者不鸣，只是少了。**
  ② **返型本身係中文之名**（c 之 `定合位` `平合位` `五限位`）：旧式限返型首字为
     ASCII，遂漏此三函。—— **写式之时，心里默认了「型名是英文」。**
  ③ **一名二函之真重载**（cpp 之 `諸段`，2647 与 2669）：二者签名不同，
     皆真函，非误。旧法「首见即取」会把术文挂在错的那个上。
     —— **此正是 0920/0921 连犯三次之「按名索物」。**故本器改返**位之列**，
     不返单位；择其一者，须自道其所以择（见 `择术函`）。

用法：from 函之位 import 诸版, 函之位, 挂注
"""
import os, re

本 = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(本)

# 版名, 路, 注符, 落处（"内"＝函身之首·缩进四　"上"＝函之上·顶格）
诸版 = [
    ("rust", "授时历rust/授時歷.rs",   "//", "内"),
    ("py",   "授时历py/授時歷七章.py",  "#",  "上"),
    ("cpp",  "授时历cpp/授時歷.hpp",    "//", "上"),
    ("c",    "授时历c/授時歷.c",        "//", "上"),
]
_版表 = {x[0]: x for x in 诸版}

_式 = {
    "rust": re.compile(r"^pub fn ([一-鿿\w]+)\s*[(<]"),
    "py":   re.compile(r"^def ([一-鿿\w]+)\s*\("),
    # cpp/c：顶格之定义 —— 括号前之末一词即其名
    # 〔返型可中可英〕c 之 `定合位 定合定積定星(…)` 与 `double 帶食既(…)` 同属此形
    "cpp":  re.compile(r"^(?:inline|static|constexpr)[一-鿿\w\s:<>,*&]*?([一-鿿\w]+)\s*\("),
    "c":    re.compile(r"^(?:static\s+)?[一-鿿A-Za-z_][一-鿿\w\s*]*?[\s*]([一-鿿\w]+)\s*\("),
}
# 名顶格独立成行者（返型在上一行）
_裸名 = re.compile(r"^([一-鿿\w]+)\s*\(")
# 〔免〕非函而合其形者
_免 = {"if", "for", "while", "switch", "return", "sizeof", "struct", "union",
       "enum", "else", "do", "case", "typedef"}


def _上溯返型(L, i):
    """名顶格独立成行者，其宣言之首在上一行（返型）。上溯至该行，使注不割裂一句宣言。"""
    j = i - 1
    if j < 0: return i
    t = L[j].strip()
    if (t and not t.startswith(("//", "/*", "*", "#"))
            and not t.endswith((";", "{", "}", "*/"))):
        return j
    return i


def _扫(版, L):
    """→ {函名: [(起行, 是否单行成函), …]}　**返列不返单**，一名数函者尽列之。"""
    式 = _式[版]
    位 = {}
    for i, l in enumerate(L):
        if 版 in ("cpp", "c") and l.rstrip().endswith(";"): continue   # 宣，非定义
        m = 式.match(l); 起 = i
        if not m and 版 in ("cpp", "c"):
            m = _裸名.match(l)
            if m: 起 = _上溯返型(L, i)
        if not m: continue
        n = m.group(1)
        if n in _免: continue
        单 = l.rstrip().endswith("}") if 版 != "py" else False
        位.setdefault(n, []).append((起, 单))
    return 位


def 函之位(版):
    """→ (行列, {函名: [(起行, 单行否), …]}, 注符, 落处)"""
    _n, 路, 符, 落 = _版表[版]
    L = open(os.path.join(根, 路), encoding="utf-8").read().split("\n")
    return L, _扫(版, L), 符, 落


def 择术函(L, 诸位):
    """一名数函者，择其当挂术文之一 —— **并道其所以择**。

    所据：术函之上必有 `元史:` 之头注（四版皆然，係人手所书之旧注）。
      若只一者有之，取之；若皆有或皆无，则**不择**，返 None 令其鸣，
      —— **宁可鸣而待人看，不可默取其一。**
    → (起行, 单行否, 择之由) 或 (None, None, 因何不能择)
    """
    if len(诸位) == 1: return 诸位[0][0], 诸位[0][1], "只一"
    有史 = []
    for 起, 单 in 诸位:
        j = 起 - 1; 见 = False
        while j >= 0 and L[j].strip().startswith(("//", "#", "*", "/*")):
            if "元史:" in L[j]: 见 = True; break
            j -= 1
        if 见: 有史.append((起, 单))
    if len(有史) == 1: return 有史[0][0], 有史[0][1], "上有元史之头注者独一"
    return None, None, f"{len(诸位)} 处而元史头注 {len(有史)} 处 —— 不能择，待人看"


def 挂注(版, 派, 去旧):
    """把注挂上去。

    派   ：{函名: [注之行…]}　—— 注文已带注符，不带缩进
    去旧 ：一函，收一行返真伪；真者即旧注，当先去之（幂等）
    → (新文, 所插函数, 未见之函名, 不能择者)
    """
    L, _位, 符, 落 = 函之位(版)
    出, i = [], 0
    while i < len(L):
        if 去旧(L[i]):
            while i < len(L) and 去旧(L[i]): i += 1
            continue
        出.append(L[i]); i += 1
    L = 出
    位 = _扫(版, L)                       # 去旧之後行已移，重扫
    倒, 单集, 难 = {}, set(), []
    for n in 派:
        if n not in 位: continue
        起, 单, 由 = 择术函(L, 位[n])
        if 起 is None: 难.append((n, 由)); continue
        倒[起] = n
        if 单: 单集.add(起)
    出, 插 = [], 0
    for i, l in enumerate(L):
        块 = 派.get(倒.get(i, ""), [])
        if 块 and (落 == "上" or i in 单集):
            出 += 块; 出.append(l); 插 += 1; continue
        出.append(l)
        if 块: 出 += ["    " + x for x in 块]; 插 += 1
    return "\n".join(出), 插, sorted(set(派) - set(位)), 难


if __name__ == "__main__":
    S = {}
    for 版, 路, 符, 落 in 诸版:
        L, 位, _, _ = 函之位(版)
        单 = sum(1 for v in 位.values() for _i, s in v if s)
        重 = {n: len(v) for n, v in 位.items() if len(v) > 1}
        S[版] = set(位)
        print(f"  {版:5} {len(位):4} 名 · {sum(len(v) for v in 位.values()):4} 函"
              f"（单行成函 {单:3}）　注符 {符:2}　落 {落}"
              + (f"　一名数函：{重}" if 重 else ""))
    print()
    r = S["rust"]
    for 版 in ("py", "cpp", "c"):
        print(f"  rust 有而 {版} 无（{len(r-S[版])}）：" + " · ".join(sorted(r - S[版])))
