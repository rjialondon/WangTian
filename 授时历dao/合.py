# 合：基·术 ＋ 片/*·术 ＋ 表头 ＋ 基·拍 ＋ 片/*·拍 → 授時歷.dao
# 用法：python3 合.py [--出 路径] [--片 名,名…]   （省略则合全部片，出 授時歷.dao）
import os, sys
根 = os.path.dirname(os.path.abspath(__file__))
序 = ["五星", "白道", "發斂", "交食", "黃赤中星"]
出 = os.path.join(根, "授時歷.dao"); 选 = 序
a = sys.argv[1:]
if "--出" in a: 出 = a[a.index("--出") + 1]
if "--片" in a: 选 = [n for n in a[a.index("--片") + 1].split(",") if n]
def 读(p): return open(os.path.join(根, p), encoding="utf-8").read().rstrip() + "\n"
def 有(p): return os.path.exists(os.path.join(根, p))
术 = [读("根率.dao"), 读("基·术.dao")] + [读(f"片/{n}·术.dao") for n in 序 if n in 选 and 有(f"片/{n}·术.dao")]
拍 = ['兑 "#\\t授時歷对拍\\tv1"\n', 读("基·拍.dao")] + [读(f"片/{n}·拍.dao") for n in 序 if n in 选 and 有(f"片/{n}·拍.dao")]
open(出, "w", encoding="utf-8").write("\n".join(术) + "\n" + "".join(拍) + "\n艮 卷终\n")   # 卷尾须「艮 卷终」（1004 起·谦「君子有终」）
