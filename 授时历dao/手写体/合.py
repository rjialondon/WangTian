# 手写体：照元史術文、用道码本事（恒全·、商余句、恰算）而写，不照 rust 逐函；与 術文體 同靶同账
# 合：根率 ＋ 助 ＋ 算子 ＋ 片/*·术 ＋ 表头 ＋ 片/*·拍（依对拍之序）→ 授時歷.dao
# 用法：python3 合.py [--出 路径] [--片 名,名…]
import os, re, sys
根 = os.path.dirname(os.path.abspath(__file__))
术序 = ["步氣朔", "日月", "五星", "白道", "發斂", "交食", "黃赤中星"]
拍序 = ["步氣朔", "日月", "次氣", "五星", "白道", "發斂", "交食", "黃赤中星"]
出 = os.path.join(根, "授時歷.dao"); 选 = None
a = sys.argv[1:]
if "--出" in a: 出 = a[a.index("--出") + 1]
if "--片" in a: 选 = set(n for n in a[a.index("--片") + 1].split(",") if n) | {"步氣朔", "次氣"}
未知 = set() if 选 is None else 选 - set(拍序)
if 未知:
    print("未知片名：" + "、".join(sorted(未知)), file=sys.stderr); sys.exit(2)
def 读(p): return open(os.path.join(根, p), encoding="utf-8").read().rstrip() + "\n"
def 有(p): return os.path.exists(os.path.join(根, p))
取 = lambda n: 选 is None or n in 选
基 = [读("根率.dao"), 读("助.dao"), 读("算子.dao")]
片 = {n: 读(f"片/{n}·术.dao") for n in 术序 if 有(f"片/{n}·术.dao")}
属 = {名: n for n, 文 in 片.items() for 名 in re.findall(r'^益 "([^"]+)"[^\n]*\{', 文, re.M)}
def 需(文):
    # 益带引号立定义；召裸益名才立依赖，召【卦】之库口不属术片。
    return {属[名] for 名 in re.findall(r'"(?:\\.|[^"\\])*"|#[^\n]*|(?<!\S)召[ \t]+([^\s"{}【]+)', 文) if 名 in 属}
拍 = ['兑 "#\\t授時歷对拍\\tv1"\n'] + [读(f"片/{n}·拍.dao") for n in 拍序 if 取(n) and 有(f"片/{n}·拍.dao")]
# 现役香炉开跑前查全卷召益：所选术片的未走分支也须补齐依赖，拍片仍依人选。
术选 = {n for n in 片 if 取(n)}
while True:
    依 = 需("\n".join(基 + 拍 + [片[n] for n in 术序 if n in 术选]))
    if 依 <= 术选: break
    术选 |= 依
术 = 基 + [片[n] for n in 术序 if n in 术选]
# 始句「震 卷首 展」须是整卷最前之十四字节（2026-11-28 道码立律：卷以始句起、以终句收，头尾相配）；片只供拼接，不带始句。
open(出, "w", encoding="utf-8").write("震 卷首 展\n" + "\n".join(术) + "\n" + "".join(拍) + "\n艮 卷终\n")   # 主卷末行顶格「艮 卷终」；片只供拼接，不逐片加篇终（1010—1011 立律）
