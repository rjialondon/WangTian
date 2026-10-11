# 手写体：照元史術文、用道码本事（恒全·、商余句、恰算）而写，不照 rust 逐函；与 術文體 同靶同账
# 合：根率 ＋ 助 ＋ 算子 ＋ 片/*·术 ＋ 表头 ＋ 片/*·拍（依对拍之序）→ 授時歷.dao
# 用法：python3 合.py [--出 路径] [--片 名,名…]
import os, sys
根 = os.path.dirname(os.path.abspath(__file__))
术序 = ["步氣朔", "日月", "五星", "白道", "發斂", "交食", "黃赤中星"]
拍序 = ["步氣朔", "日月", "次氣", "五星", "白道", "發斂", "交食", "黃赤中星"]
出 = os.path.join(根, "授時歷.dao"); 选 = None
a = sys.argv[1:]
if "--出" in a: 出 = a[a.index("--出") + 1]
if "--片" in a: 选 = set(n for n in a[a.index("--片") + 1].split(",") if n) | {"步氣朔", "次氣"}
def 读(p): return open(os.path.join(根, p), encoding="utf-8").read().rstrip() + "\n"
def 有(p): return os.path.exists(os.path.join(根, p))
取 = lambda n: 选 is None or n in 选
术 = [读("根率.dao"), 读("助.dao"), 读("算子.dao")] + [读(f"片/{n}·术.dao") for n in 术序 if 取(n) and 有(f"片/{n}·术.dao")]
拍 = ['兑 "#\\t授時歷对拍\\tv1"\n'] + [读(f"片/{n}·拍.dao") for n in 拍序 if 取(n) and 有(f"片/{n}·拍.dao")]
open(出, "w", encoding="utf-8").write("\n".join(术) + "\n" + "".join(拍) + "\n艮 卷终\n")   # 卷尾须「艮 卷终」（1004 起·谦「君子有终」）
