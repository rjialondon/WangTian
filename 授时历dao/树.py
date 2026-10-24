# 树：某术一路调到底之树 —— 根（元史所载之数）· 率（由根算出）· 表 · 术
# 用法：python3 树.py 定朔          打其树
#       python3 树.py --全          诸术之深与所落之根数
import os, re, sys
根 = os.path.dirname(os.path.abspath(__file__))
件 = ["根率.dao", "基·术.dao"] + [f"片/{n}·术.dao" for n in ["五星", "白道", "發斂", "交食", "黃赤中星"]]
函 = {}
for p in 件:
    s = open(os.path.join(根, p), encoding="utf-8").read()
    for m in re.finditer(r'^益 "([^"]+)"[^\n]*\{\n', s, re.M):
        d, i = 1, m.end()
        while d: d += (s[i] == "{") - (s[i] == "}"); i += 1
        函[m.group(1)] = (p, s[m.end():i])
助 = {"化浮", "整模", "浮模", "整除", "定点", "截整"} | {n for n in 函 if n.startswith("成列")}
率文 = open(os.path.join(根, "根率.dao"), encoding="utf-8").read()
根名 = set(re.findall(r'益 "([^"]+)" \{\n    乾 "果" [0-9.]+\n\}', 率文))
def 召(n):
    # 立益带号，召益裸名；略过字串与注，亦收行内分支之召。
    return [c for c in dict.fromkeys(re.findall(
        r'"(?:\\.|[^"\\])*"|#[^\n]*|(?<!\S)益[ \t]+([^\s"{}]+)', 函[n][1])) if c]
def 类(n):
    if n in 根名: return "根"
    if 函[n][0] == "根率.dao": return "率"
    if n.endswith("表") and all(c == "化浮" or c.startswith("成列") for c in 召(n)): return "表"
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
    打(sys.argv[1] if len(sys.argv) > 1 else "定朔")
