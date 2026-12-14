"""离线对照三类证据。按年份显示留验残差，误差的符号一律为本法减参考。"""
import argparse
import math
from pathlib import Path

from 定数 import 分组, 读冬至
from 外证.取冬至 import 留验段
from 岁实消长 import 推冬至, 日周, 甲子表, 诸法


def 残差(年, 参考, 名):
    动力时, 时差 = 参考
    数 = 推冬至(年, 诸法[名])
    地方差 = 数.总积 - (动力时 - 时差)
    if 名 == "研究":
        return 地方差, 数.总积 + 数.时差 - 动力时, 数.时差 - 时差
    return (地方差,)


def 统计(差列):
    分钟 = [float(差 * 1440 / 日周) for 差 in 差列]
    均 = math.fsum(分钟) / len(分钟)
    方根 = math.sqrt(math.fsum(差**2 for 差 in 分钟) / len(分钟))
    峰 = max(map(abs, 分钟))
    return f"{均:+.3f}\t{方根:.3f}\t{峰:.3f}"


def 星历对照(表):
    print("JPL DE441 回推对照，分钟，正数为晚")
    print("样本\t条数\t方案\t平均偏差\t均方根\t最大绝对差")
    分段 = {段: [年 for 年 in 表 if 分组(年) == 段] for 段 in ("定数", "留验")}
    for 首, 末 in 留验段:
        分段[f"{首}–{末}"] = [年 for 年 in 表 if 首 <= 年 <= 末]
    for 段, 年表 in 分段.items():
        for 名 in 诸法:
            列 = zip(*(残差(年, 表[年], 名) for 年 in 年表))
            for 后缀, 差列 in zip(("", "·动力时", "·时差"), 列):
                print(段, len(年表), 名 + 后缀, 统计(差列), sep="\t")


def 逐年(表):
    print("冬至年", "分组", *诸法, "研究·动力时", "研究·时差", sep="\t")
    for 年, 参考 in 表.items():
        秒 = (f"{float(差 * 86400 / 日周):+.4f}" for 名 in 诸法 for 差 in 残差(年, 参考, 名))
        print(年, 分组(年), *秒, sep="\t")


def 史料(仓):
    靶 = 仓 / "授时历rust" / "冬至四十八事·靶.tsv"
    录 = []
    for 行 in 靶.read_text(encoding="utf-8").splitlines():
        if not 行 or 行.startswith("#"):
            continue
        年, 载历, 刻, 题记, 纪年 = 行.split("\t")
        if 载历 not in 甲子表 or (题记 and 题记 not in 甲子表):
            raise ValueError(纪年)
        录.append((int(年), 载历, int(刻), 题记))
    if len(录) != 48 or sum(bool(项[3]) for 项 in 录) != 47:
        raise ValueError("四十八事条数或题记有变")
    return 录


def 载刻差(数, 载历, 刻):
    """刻差取最短有向间隔，处理癸亥与甲子交界。"""
    差 = 数.总积 - 甲子表.index(载历) * 日周 - 刻 * (日周 // 100)
    return ((差 + 30 * 日周) % (60 * 日周) - 30 * 日周) / (日周 // 100)


def 古今对照(录):
    print("\n《元史》冬至四十八事，分开看历算答案与题记。早于 400 年的研究结果含外推。")
    print("方案\t同载历日/48\t载刻差<半刻/48\t平均绝对差(刻)\t同题记日/47\t同题记日（400 年起）")
    for 名, 法 in 诸法.items():
        同载 = 同题 = 段内同题 = 段内 = 0
        刻差 = []
        for 年, 载历, 刻, 题记 in 录:
            数 = 推冬至(年, 法)
            支 = 甲子表[数.日序]
            刻差.append(abs(载刻差(数, 载历, 刻)))
            同载 += 支 == 载历
            同题 += 支 == 题记
            if 年 >= 400 and 题记:
                段内 += 1
                段内同题 += 支 == 题记
        print(名, 同载, sum(差 < .5 for 差 in 刻差), f"{math.fsum(刻差) / len(刻差):.3f}",
              同题, f"{段内同题}/{段内}", sep="\t")


if __name__ == "__main__":
    命令 = argparse.ArgumentParser(description=__doc__)
    命令.add_argument("--逐年", action="store_true", help="输出全表逐年偏差，单位秒")
    命令.add_argument("--仓", type=Path, default=Path(__file__).resolve().parent.parent)
    参数 = 命令.parse_args()
    表 = 读冬至()
    if 参数.逐年:
        逐年(表)
    else:
        星历对照(表)
        古今对照(史料(参数.仓))
