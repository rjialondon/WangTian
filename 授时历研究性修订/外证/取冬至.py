"""按地心太阳视黄经 270° 取冬至。可选联网步骤，仅将结果写到标准输出。"""
import csv
import subprocess
import sys
from urllib.parse import urlencode

留验段 = ((1110, 1390), (1650, 1700), (1800, 1850))


# 年是冬至发生的公元年。先划整段留验，再对世祖年间、两处百年边界加密。
def 样本():
    年集 = set(range(400, 1901, 10))
    for 首, 末 in [(1178, 1182), (1277, 1295), (1378, 1382), (1650, 1700), (1800, 1850)]:
        年集.update(range(首, 末 + 1))
    return sorted(年集)


def 分组(年):
    if any(首 <= 年 <= 末 for 首, 末 in 留验段):
        return "留验"
    return "定数"


def 查表(时刻):
    参数 = dict(format="text", COMMAND="'10'", OBJ_DATA="NO", MAKE_EPHEM="YES",
              EPHEM_TYPE="OBSERVER", CENTER="'500@399'", QUANTITIES="'30,31'",
              TIME_TYPE="UT", CSV_FORMAT="YES", EXTRA_PREC="YES", CAL_FORMAT="BOTH",
              TIME_DIGITS="SECONDS", TLIST=" ".join(f"'{时:.8f}'" for 时 in 时刻))
    地址 = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urlencode(参数).replace("+", "%20")
    文 = subprocess.check_output(["curl", "-L", "--fail", "--silent", "--show-error",
                                 "--max-time", "40", "--retry", "2", 地址], text=True)
    if not all(词 in 文 for 词 in ("Sun (10)", "Earth (399)", "GEOCENTRIC", "DE441",
                                       "TDB-UT", "ObsEcLon", "$$SOE", "$$EOE")):
        raise ValueError("星历、参考点或栏目有变，请复核 Horizons 回应。\n" + 文[:500])
    表 = list(csv.reader(文.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()))
    if len(表) != len(时刻):
        raise ValueError("星历缺行")
    出 = []
    for 时, 行 in zip(时刻, 表):
        日, 时差, 黄经 = map(float, (行[1], 行[4], 行[5]))
        if abs(日 - 时) > 1e-7 or not 268 < 黄经 < 272:
            raise ValueError(行)
        出.append((日, 时差, 黄经))
    return 出


def 求冬至(年表):
    # 由原文历元气应给出粗略中心。地心观测，地方时平移只用于取起点。
    中心 = [2188925.5 + .06 - 466 / 1440 + (年 - 1280) * 365.2425 for 年 in 年表]
    端 = 查表([日 + 偏移 for 日 in 中心 for 偏移 in (-.55, .55)])
    近值 = []
    for 左, 右 in zip(端[::2], 端[1::2]):
        if not 左[2] < 270 < 右[2]:
            raise ValueError((左, 右))
        近值.append(左[0] + (270 - 左[2]) * (右[0] - 左[0]) / (右[2] - 左[2]))
    # 回查一次，用局部斜率扣除线性插值的余差。
    for 年, (日, 时差, 黄经), 左, 右 in zip(年表, 查表(近值), 端[::2], 端[1::2]):
        if abs(黄经 - 270) > 0.0002:
            raise ValueError((年, 黄经))
        冬至 = 日 + (270 - 黄经) * (右[0] - 左[0]) / (右[2] - 左[2])
        yield 年, 分组(年), f"{冬至:.8f}", f"{时差:.6f}"


if __name__ == "__main__":
    表 = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    表.writerow(["冬至年", "分组", "冬至JD_UT1", "TDB减UT1秒"])
    年表 = 样本()
    for 始 in range(0, len(年表), 22):
        表.writerows(求冬至(年表[始:始+22]))
