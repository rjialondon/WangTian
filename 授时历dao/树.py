# 树：某术一路调到底之树 —— 根（元史所载之数）· 率（由根算出）· 表 · 术
# 用法：python3 树.py 定朔          打其树
#       python3 树.py --全          诸术之深与所落之根数
import os, re, sys
根 = os.path.dirname(os.path.abspath(__file__))
件 = ["根率.dao", "基·术.dao"] + [f"片/{n}·术.dao" for n in ["五星", "白道", "發斂", "交食", "黃赤中星"]]
def 词(文, 件名):
    """只交码词；注释略过，字符串整件保留，其内括号不参与块界。"""
    出 = []; 位 = 0
    while 位 < len(文):
        字 = 文[位]
        if 字.isspace():
            位 += 1; continue
        if 字 == "#":
            末 = 文.find("\n", 位)
            位 = len(文) if 末 < 0 else 末 + 1
            continue
        起 = 位
        if 字 == '"':
            位 += 1
            while 位 < len(文):
                if 文[位] == "\\": 位 += 2; continue
                if 文[位] == '"':
                    位 += 1; break
                位 += 1
            else:
                raise ValueError(f"{件名}:{文.count(chr(10), 0, 起) + 1} 字串未阖")
            出.append(("串", 文[起:位])); continue
        if 字 in "{}":
            出.append((字, 字)); 位 += 1; continue
        while 位 < len(文) and not 文[位].isspace() and 文[位] not in '{}"#':
            位 += 1
        出.append(("词", 文[起:位]))
    return 出

函 = {}
for p in 件:
    码词 = 词(open(os.path.join(根, p), encoding="utf-8").read(), p)
    位 = 0
    while 位 < len(码词):
        if 码词[位] != ("词", "益") or 位 + 1 >= len(码词) or 码词[位 + 1][0] != "串":
            位 += 1; continue
        名 = 码词[位 + 1][1][1:-1]
        首 = 位 + 2
        while 首 < len(码词) and 码词[首][0] == "串": 首 += 1
        if 首 >= len(码词) or 码词[首][0] != "{":
            raise ValueError(f"{p} 益「{名}」定义未见块首")
        深 = 1; 末 = 首 + 1
        while 末 < len(码词) and 深:
            深 += (码词[末][0] == "{") - (码词[末][0] == "}")
            末 += 1
        if 深: raise ValueError(f"{p} 益「{名}」块未阖")
        if 名 in 函: raise ValueError(f"{p} 益「{名}」与 {函[名][0]} 重名，树不能默取后一件")
        函[名] = (p, 码词[首 + 1:末 - 1])
        位 = 末
if not 函: sys.exit("无术定义，不能成树")
# 现役算之助不展开为历法之根。
助 = {"化分", "整模", "分模", "整除", "定点", "截整"} | {n for n in 函 if n.startswith("成列")}
根名 = {n for n, (p, 体) in 函.items() if p == "根率.dao" and len(体) == 3
        and 体[:2] == [("词", "乾"), ("串", '"果"')]
        and 体[2][0] == "词" and re.fullmatch(r"[0-9.]+", 体[2][1])}
def 召(n):
    # 益带号立定义，召裸名唤益；带接名或直写【卦】之召库均不作益边。
    体 = 函[n][1]
    return list(dict.fromkeys(体[i + 1][1] for i in range(len(体) - 1)
                             if 体[i] == ("词", "召") and 体[i + 1][0] == "词"
                             and not 体[i + 1][1].startswith("【")))
失召 = [(n, c) for n in 函 for c in 召(n) if c not in 函]
if 失召:
    sys.exit("调用未见定义，不能成树：" + "、".join(f"{n} → {c}" for n, c in 失召))
def 类(n):
    if n in 根名: return "根"
    if 函[n][0] == "根率.dao": return "率"
    if n.endswith("表") and all(c == "化分" or c.startswith("成列") for c in 召(n)): return "表"
    return "术"
def 调(n): return [c for c in 召(n) if c in 函 and c not in 助 and c != n]
def 打(n, 深=0, 已=None):
    已 = set() if 已 is None else 已
    重 = n in 已; 已.add(n)
    print("  " * 深 + f"{n}〔{类(n)}〕" + ("  …见上" if 重 and 调(n) else ""))
    if not 重:
        for c in 调(n): 打(c, 深 + 1, 已)
def 底(n, 走=None):
    走 = set() if 走 is None else 走
    if n in 走: return set(), 0
    # 只截当前路径之环；兄弟分支仍须各自展开，才能求得最长深度。
    走 = 走 | {n}; 根集, 深 = set(), 0
    for c in 调(n):
        if 类(c) == "根": 根集.add(c); 深 = max(深, 1)
        else:
            r, d = 底(c, 走); 根集 |= r; 深 = max(深, d + 1)
    return 根集, 深
if "--全" in sys.argv:
    行 = [(n, *底(n)) for n in 函 if 类(n) == "术"]
    for n, r, d in sorted(行, key=lambda x: (-x[2], -len(x[1]))):
        print(f"{n:<12} 深 {d:>2} · 落根 {len(r):>2}")
    print(f"\n根 {sum(类(n)=='根' for n in 函)} · 率 {sum(类(n)=='率' for n in 函)} · 表 {sum(类(n)=='表' for n in 函)} · 术 {len(行)}")
else:
    名 = sys.argv[1] if len(sys.argv) > 1 else "定朔"
    if 名 not in 函: sys.exit(f"未知术名：{名}")
    打(名)
