# 原句·查：術文體之码，行尾所标之句须逐字见于元史，且依元史之序。
#   术首（或术中）以 `# 元史:行号 …` 立锚；其下诸行行尾之 `# 句` 须在锚後 60 行内、且不先於前句。
#   行尾注以「〔」起者係本观之按，不作引句，只计数；「…」隔开之诸段须依序见；
#   以「↻」起者係循环中复行之句，只验其在窗内，不验其序。
# 用法：python3 原句·查.py [片名…]        → 不合或零引句则 exit 1；缺片则 exit 2
import os, re, sys
根 = os.path.dirname(os.path.abspath(__file__))
史 = open(os.path.join(根, "../../藏经阁/房/礼部/元史.md"), encoding="utf-8").read().split("\n")
去 = re.compile(r"[\s，。、；：？！「」『』（）()·—\-*＊〔〕\[\]]")
def 窗(n): return 去.sub("", "".join(史[n - 1:n + 60]))
def 分注(行, 串中):
    """只取引号外的井号；续行串的状态交给下一行，串内不能立锚。"""
    转义 = False
    for 位, 字 in enumerate(行):
        if 串中:
            if 转义: 转义 = False
            elif 字 == "\\": 转义 = True
            elif 字 == '"': 串中 = False
        elif 字 == '"': 串中 = True
        elif 字 == "#": return 行[:位], 行[位 + 1:].strip(), 串中
    return 行, None, 串中

片目 = os.path.join(根, "片")
if not os.path.isdir(片目): sys.exit("❗ 无术片源码目录可验")
现片 = {f[:-len("·术.dao")] for f in os.listdir(片目) if f.endswith("·术.dao") and os.path.isfile(os.path.join(片目, f))}
if not 现片 and not sys.argv[1:]: sys.exit("❗ 无术片源码可验")
# 无参数为全验：七片须齐，现存新增术片也须逐一验过。
必片 = {"步氣朔", "日月", "五星", "白道", "發斂", "交食", "黃赤中星"}
片 = list(dict.fromkeys(sys.argv[1:])) if sys.argv[1:] else sorted(现片 | 必片)
未知 = [名 for 名 in 片 if 名 not in 现片]
if 未知:
    print("❗ 未知或缺失术片：" + "、".join(未知), file=sys.stderr)
    sys.exit(2)
合 = 不 = 按 = 行数 = 句行 = 引句 = 0
for 名 in 片:
    p = os.path.join(根, "片", 名 + "·术.dao")
    锚 = None; 位 = 0; 文 = ""; 本片引句 = 0; 串中 = False
    for i, l in enumerate(open(p, encoding="utf-8"), 1):
        s = l.rstrip("\n")
        码, 句, 串中 = 分注(s, 串中)
        if 句 is not None and not 码.strip():
            m = re.match(r"元史:(\d+)", 句)
            if m: 锚 = int(m.group(1)); 文 = 窗(锚); 位 = 0
            continue
        if not s.strip() or s.strip() in ("}", "{"): continue
        行数 += 1
        if 句 is None: continue
        句行 += 1
        if 句.startswith("〔"): 按 += 1; continue
        本片引句 += 1; 引句 += 1
        if 锚 is None: 不 += 1; print(f"❗ {名}:{i} 无锚：{句}"); continue
        环 = 句.startswith("↻")
        段 = [去.sub("", x) for x in 句.lstrip("↻").split("…") if 去.sub("", x)]
        if not 段:
            不 += 1; print(f"❗ {名}:{i} 引句为空：{句}"); continue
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
    if 串中:
        不 += 1; print(f"❗ {名} 字串未阖，不能确认原句边界")
    if 本片引句 == 0:
        不 += 1; print(f"❗ {名} 未验到任何原句（源码为空或只有本观之按，不能作通过）")
print(f"原句·查 ── 码行 {行数} · 标句之行 {句行}（引句 {引句} · 本观之按 {按}）· 合 {合} · 不合 {不}")
sys.exit(1 if 不 else 0)
