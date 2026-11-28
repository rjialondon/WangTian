# 合：根率 ＋ 助 ＋ 算子 ＋ 片/*·术 ＋ 表头 ＋ 片/*·拍（依 py 今修对拍之序）→ 授時歷今修.dao
# 用法：python3 合.py [--出 路径]
import os, sys
根 = os.path.dirname(os.path.abspath(__file__))
术序 = ["步氣朔", "日月", "五星", "白道", "發斂", "交食", "黃赤中星"]
拍序 = ["步氣朔", "日月", "次氣", "黃赤中星", "交食", "五星", "白道", "發斂", "二至"]
出 = os.path.join(根, "授時歷今修.dao")
a = sys.argv[1:]
if "--出" in a: 出 = a[a.index("--出") + 1]
def 读(p): return open(os.path.join(根, p), encoding="utf-8").read().rstrip() + "\n"
术 = [读("根率.dao"), 读("助.dao"), 读("算子.dao")] + [读(f"片/{n}·术.dao") for n in 术序]
拍 = ['兑 "#\\t授時歷今修对拍\\tv1"\n'] + [读(f"片/{n}·拍.dao") for n in 拍序]
# 始句「震 卷首 展」须是整卷最前之十四字节（2026-11-28 道码立律：卷以始句起、以终句收，头尾相配）；片只供拼接，不带始句。
open(出, "w", encoding="utf-8").write("震 卷首 展\n" + "\n".join(术) + "\n" + "".join(拍) + "\n艮 卷终\n")   # 主卷末行顶格「艮 卷终」；片只供拼接，不逐片加篇终（1010—1011 立律）
