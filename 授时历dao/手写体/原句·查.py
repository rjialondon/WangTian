# 原句·查：術文體之码，行尾所标之句须逐字见于元史，且依元史之序。
#   术首（或术中）以 `# 元史:行号 …` 立锚；其下诸行行尾之 `# 句` 须在锚後 60 行内、且不先於前句。
#   行尾注以「〔」起者係本观之按，不作引句，只计数；「…」隔开之诸段须依序见；
#   以「↻」起者係循环中复行之句，只验其在窗内，不验其序。
# 用法：python3 原句·查.py [片名…]        → 不合则 exit 1
import os, re, sys
根 = os.path.dirname(os.path.abspath(__file__))
史 = open(os.path.join(根, "../../藏经阁/房/礼部/元史.md"), encoding="utf-8").read().split("\n")
去 = re.compile(r"[\s，。、；：？！「」『』（）()·—\-*＊〔〕\[\]]")
def 窗(n): return 去.sub("", "".join(史[n - 1:n + 60]))
片 = sys.argv[1:] or sorted(f[:-len("·术.dao")] for f in os.listdir(os.path.join(根, "片")) if f.endswith("·术.dao"))
合 = 不 = 按 = 行数 = 句行 = 0
for 名 in 片:
    p = os.path.join(根, "片", 名 + "·术.dao")
    if not os.path.exists(p): continue
    锚 = None; 位 = 0; 文 = ""
    for i, l in enumerate(open(p, encoding="utf-8"), 1):
        s = l.rstrip("\n")
        m = re.match(r"\s*# 元史:(\d+)", s)
        if m: 锚 = int(m.group(1)); 文 = 窗(锚); 位 = 0; continue
        if not s.strip() or s.lstrip().startswith("#") or s.strip() in ("}", "{"): continue
        行数 += 1
        if " # " not in s: continue
        句 = s.split(" # ", 1)[1].strip(); 句行 += 1
        if 句.startswith("〔"): 按 += 1; continue
        if 锚 is None: 不 += 1; print(f"❗ {名}:{i} 无锚：{句}"); continue
        环 = 句.startswith("↻")
        段 = [去.sub("", x) for x in 句.lstrip("↻").split("…") if 去.sub("", x)]
        def 找(起):
            q = 起
            for x in 段:
                j = 文.find(x, q)
                if j < 0: return -1
                q = j + len(x)
            return q
        if 环:
            if 找(0) >= 0: 合 += 1
            else: 不 += 1; print(f"❗ {名}:{i} 不见於 元史:{锚} 之窗：{句}")
            continue
        q = 找(位)
        if q >= 0: 合 += 1; 位 = q
        elif 找(0) >= 0: 不 += 1; print(f"❗ {名}:{i} 序逆（元史:{锚} 窗内在前）：{句}")
        else: 不 += 1; print(f"❗ {名}:{i} 不见於 元史:{锚} 之窗：{句}")
print(f"原句·查 ── 码行 {行数} · 标句之行 {句行}（引句 {合+不} · 本观之按 {按}）· 合 {合} · 不合 {不}")
sys.exit(1 if 不 else 0)
