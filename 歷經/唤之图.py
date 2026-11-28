# -*- coding: utf-8 -*-
"""唤之图 —— 四版各自之「谁唤谁」，自**码**求得，不自注求。

〔何以立此器·0921 镜像迁徙〕
  《术之總目》之「倚之深」、《展之目》之「术之嵌 · 根」，皆自**唤之图**算得。
  旧器只会查 rust 源。若把 rust 所得径抄入 py/cpp/c 三版之头，
  **那是拿 rust 的事实冒充 py 的事实** —— 正是连犯三次之「按名索物」之同族。
  故三版各造其图；顺带亦是一道验：**若三版之图与 rust 不同，那是真发现。**

〔0921 正一误之承〕術目·生.py 注中已记：唤之图须自码求，不可自注求。
  rust 之〔式〕注满是 `术名(…)` 之形，一经扫入即生假环，**同一份码两跑两目**。
  今四版同此患，而 **py 尤重** —— 其 docstring 中「句一『置所求距算…』在 中積()」
  之类的话满纸皆是，文本扫描必被污染。
  故 py 不走文本，走 `ast`：**语法树里没有注释，也没有字串里的假唤。**
  rust/cpp/c 去其 `//` 与 `/* */` 而後扫。

〔助之穿〕术唤助、助又唤术者，其倚不可漏。本器只出**原图**（函→所唤之函），
  穿助之事归用者（術目·生 之 `倚()`）—— 一器一事。
"""
import ast, os, re
import 函之位 as 位器

根 = 位器.根


def _去注(版, 文):
    """去其注。py 之 `#` 注亦去 —— 用于「用了哪几个率」之扫；求唤仍走 ast。"""
    if 版 == "py":
        return "\n".join(re.sub(r"#.*", "", l) for l in 文.split("\n"))
    文 = re.sub(r"/\*.*?\*/", " ", 文, flags=re.S)
    return re.sub(r"//.*", "", 文)


def 取块(版):
    """→ {函名: 函身之文}　—— rust/cpp/c 以花括号计深定其末，py 以缩进定之。

    〔一名数函者〕其身各取，而键只一 —— 故**并之**（`諸段` 之二身合为一）。
    其唤之集本就是并集，於图无损；而挂注之事另有 择术函 管之，二事不相干。

    〔py 之块〕求唤之事 py 走 ast，不用此块；而**求「用了哪几个率」**须看原文
      （ast 只给树，量名散在各处不便）。故 py 之块亦取，以缩进定其末。
    """
    if 版 == "py":
        路 = os.path.join(根, 位器._版表["py"][1])
        L = open(路, encoding="utf-8").read().split("\n")
        块, i = {}, 0
        while i < len(L):
            m = re.match(r"^def ([一-鿿\w]+)\s*\(", L[i])
            if m:
                j = i + 1
                while j < len(L) and (not L[j].strip() or L[j][:1] in " \t"): j += 1
                块[m.group(1)] = "\n".join(L[i:j]); i = j
            else: i += 1
        return 块
    L, 位, _符, _落 = 位器.函之位(版)
    块 = {}
    for n, 诸 in 位.items():
        身 = []
        for 起, 单 in 诸:
            d, j, 开 = 0, 起, False
            while j < len(L):
                t = _去注(版, L[j]); d += t.count("{") - t.count("}")
                if "{" in t: 开 = True
                if 开 and d <= 0: break
                j += 1
            身.append("\n".join(L[起:j + 1]))
        块[n] = "\n\n".join(身)
    return 块


def _py图():
    """py 之图，自语法树求 —— 注与字串皆不入。

    〔亦取嵌套之函〕py 中偶有函中之函；其唤归外函（其唤之链本就经外函而通）。
    """
    路 = os.path.join(根, 位器._版表["py"][1])
    树 = ast.parse(open(路, encoding="utf-8").read())
    顶 = [n for n in 树.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    全 = {n.name for n in 顶}
    图 = {}
    for f in 顶:
        唤 = set()
        for x in ast.walk(f):
            if isinstance(x, ast.Call):
                t = x.func
                名 = (t.id if isinstance(t, ast.Name)
                      else t.attr if isinstance(t, ast.Attribute) else None)
                if 名 and 名 != f.name and 名 in 全: 唤.add(名)
        图[f.name] = 唤
    return 图


def 图(版):
    """→ {函名: {所唤之函名…}}"""
    if 版 == "py": return _py图()
    块 = 取块(版); 全 = set(块)
    图 = {}
    for f, t in 块.items():
        # 〔立此器之日，自己先犯一次〕`取块` 所存者係**带注之身**（`_去注` 只用于数花括号）。
        #   初版径在此身上扫唤，遂把注中之 `术名(…)` 一并扫了进来，生出三个假环 ——
        #   **正是本器开篇所戒之病，写戒的人当场犯之。**
        #   〔何以当场就露〕因先立了「环之查」，环一出即知有假边。
        #   **先立查再落笔，错就只活一步。**
        图[f] = {g for g in 全 if g != f
                 and re.search(r"(?<![一-鿿\w])" + re.escape(g) + r"\s*\(", _去注(版, t))}
    return 图


if __name__ == "__main__":
    import sys
    G = {版: 图(版) for 版, _, _, _ in 位器.诸版}
    for 版 in G:
        n = sum(len(v) for v in G[版].values())
        print(f"  {版:5} {len(G[版]):4} 函 · {n:5} 条唤")
    print()
    # 环之查 —— 有环则深之值随迭代序而变，**同一份码两跑两目**
    for 版, g in G.items():
        环 = []
        状 = {}
        def 走(u, 径):
            状[u] = 1
            for v in g.get(u, ()):
                if 状.get(v) == 1: 环.append(" → ".join(径[径.index(v):] + [v]) if v in 径 else f"{u} → {v}")
                elif 状.get(v) is None: 走(v, 径 + [v])
            状[u] = 2
        import sys as _s; _s.setrecursionlimit(10000)
        for u in g:
            if 状.get(u) is None: 走(u, [u])
        print(f"  {版:5} 环 {len(环)}" + (f"：{环[:3]}" if 环 else "　✅ 无环"))
