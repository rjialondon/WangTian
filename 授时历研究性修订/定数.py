"""从离线冬至表重算两组三项式。只读，结果送标准输出。"""
import csv
from fractions import Fraction
from pathlib import Path
from 外证.取冬至 import 分组, 样本

根 = Path(__file__).resolve().parent
日周 = 10**12  # 一格是授时历一分的亿分之一
历元 = 1280  # 冬至发生年，历经年为 1281
甲子初 = Fraction(2188871) - Fraction(1, 2) - Fraction(466, 1440)  # JD_UT1


def 读冬至(路径=根 / "外证" / "冬至.tsv"):
    结果 = {}
    with 路径.open(encoding="utf-8") as 表:
        行 = csv.reader(表, delimiter="\t")
        if next(行) != ["冬至年", "分组", "冬至JD_UT1", "TDB减UT1秒"]:
            raise ValueError("冬至表列名有变")
        for 年文, 段, 日文, 差文 in 行:
            年 = int(年文)
            时差 = Fraction(差文) * 日周 / 86400
            地方 = (Fraction(日文) - 甲子初) * 日周
            粗值 = (550600 + (年 - 历元) * 3652425) * 10**8
            if 年 in 结果 or 分组(年) != 段 or abs(地方 - 粗值) > 日周 / 2:
                raise ValueError(f"重复、分组有误或时刻越界，冬至年 {年}")
            结果[年] = 地方 + 时差, 时差
    if list(结果) != 样本():
        raise ValueError("冬至表缺行、乱序或多行")
    return 结果


def 三项拟合(点):
    """等权最小二乘，精确分数解正规方程，只在最后一步舍入到整格。"""
    矩 = [sum(距**次 for 距, _ in 点) for 次 in range(5)]
    方程 = [list(map(Fraction, 矩[次:次+3])) + [sum(值 * 距**次 for 距, 值 in 点)]
          for 次 in range(3)]
    for 列 in range(3):
        除数 = 方程[列][列]
        if not 除数:
            raise ValueError("定数年份不足")
        方程[列] = [数 / 除数 for 数 in 方程[列]]
        for 行 in range(3):
            if 行 != 列:
                倍数 = 方程[行][列]
                方程[行] = [旧 - 倍数 * 新 for 旧, 新 in zip(方程[行], 方程[列])]
    return tuple(round(行[-1]) for 行 in 方程)


def 定数(表):
    定数年 = [年 for 年 in 样本() if 分组(年) == "定数"]
    return tuple(三项拟合([(年 - 历元, 表[年][列]) for 年 in 定数年]) for 列 in (0, 1))


if __name__ == "__main__":
    for 名, 系数 in zip(("冬至动力时", "动力时减世界时"), 定数(读冬至())):
        print(名, *系数, sep="\t")
