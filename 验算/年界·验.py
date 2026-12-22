"""从相邻甲子还原冬至，独立核对原文与今修四版置閏；不改源码和存靶。"""
from pathlib import Path
import argparse
import importlib.util
import json
import os
import re
import subprocess
import tempfile

根 = Path(__file__).resolve().parents[1]

def 核(条件, 说明):
    if not 条件:
        raise SystemExit(f"❗ {说明}")

def 载(路径):
    规格 = importlib.util.spec_from_file_location("历", 路径)
    历 = importlib.util.module_from_spec(规格)
    规格.loader.exec_module(历)
    return 历

def 各月中氣(历, 年):
    # 验算走另一条路。冬至应在天正經朔起的一朔實之内，若回绕则加一旬周。
    朔 = 历.定朔(年, 14)
    日, 分 = 历.天正冬至(年)
    冬 = 日 * 历.日周 + 分
    if 冬 < 朔[0]["經"]:
        冬 += 历.旬周
    核(0 <= 冬 - 朔[0]["經"] < 历.朔實, f"{年} 冬至与經朔的间距")
    中氣 = [冬 + i * 2 * 历.氣策 for i in range(15)]
    # 先找到每个中气所在的朔日区间，再计数。朔日0时至合朔时刻也属当月。
    from bisect import bisect_right
    日列 = [项["定"] // 历.日周 for 项 in 朔]
    归月 = [bisect_right(日列, 氣 // 历.日周) for 氣 in 中氣]
    return [归月.count(序) for 序 in range(1, len(日列))]


def 核月表(历, 年):
    # 雨水到下一个雨水。直接从两边的雨水日定位正月，独立于月名累计法。
    from bisect import bisect_right
    朔 = 历.定朔(年, 18)
    日列 = [项["定"] // 历.日周 for 项 in 朔]
    日, 分 = 历.天正冬至(年)
    冬 = 日 * 历.日周 + 分
    if 冬 < 朔[0]["經"]:
        冬 += 历.旬周
    正名 = [bisect_right(日列, (冬 + i * 2 * 历.氣策) // 历.日周) - 1 for i in range(2, 15)]
    预期 = []
    for 月, (首, 后) in enumerate(zip(正名, 正名[1:]), 1):
        核(后 - 首 in (1, 2), f"{年} {月} 中气间距")
        for 序 in range(首, 后):
            预期.append((月, int(序 != 首), 朔[序]["定"]))
    实得 = [(月, int(bool(閏)), 分) for (閏, 月), 分 in 历.年内月朔(年).items()]
    核(实得 == 预期 and len(实得) in (12, 13), f"{年} 朔日、月名或闰位")
    return [f"月 {年} {月} {閏} {分:.3f}" for 月, 閏, 分 in 预期]


# 三版均调用实际术函，只输出月序所对应的中气数、无中气标记。
探针 = {
    "rust": """#![allow(dead_code, non_upper_case_globals, non_snake_case, uncommon_codepoints)]
#[path = "數表.rs"] mod 數表;
#[path = "授時歷.rs"] mod 授時歷;
use 授時歷::*;
fn main() {
    for 年 in 1281..=1368 {
        for 位 in 年内月朔(年, 原文) {
            println!("月 {} {} {} {:.3}", 年, 位.月, 位.閏 as i32, 位.定朔);
        }
        for 月 in 置閏(年, 原文, 14) {
            println!("{} {} {} {}", 年, 月.月, 月.含中氣, 月.無中氣 as i32);
        }
    }
}
""",
    "cpp": """#include "授時歷.hpp"
#include <cstdio>
int main() {
    for (int 年 = 1281; 年 <= 1368; ++年) {
        for (const auto &位 : 授時歷::年内月朔(年))
            std::printf("月 %d %d %d %.3f\\n", 年, 位.月, int(位.閏), 位.定朔);
        for (const auto &月 : 授時歷::置閏(年, 14))
            std::printf("%d %d %d %d\\n", 年, 月.月, 月.含中氣, int(月.無中氣));
    }
}
""",
    "c": """#include "授時歷.h"
#include <stdio.h>
int main(void) {
    閏位 月[13];
    for (int 年 = 1281; 年 <= 1368; ++年) {
        月朔 月列[13];
        int 月数 = 年内月朔(年, 原文, 月列);
        for (int i = 0; i < 月数; ++i)
            printf("月 %d %d %d %.3f\\n", 年, 月列[i].月, 月列[i].閏, 月列[i].定朔);
        int 数 = 置閏(年, 原文, 14, 月);
        for (int i = 0; i < 数; ++i)
            printf("%d %d %d %d\\n", 年, 月[i].月, 月[i].含中氣, 月[i].無中氣);
    }
}
"""
}
编译 = {"rust": ["rustc", "--edition", "2021", "--crate-name", "calendar", "-"],
        "cpp": ["c++", "-std=c++17", "-x", "c++", "-"],
        "c": ["cc", "-std=c11", "授時歷.c", "數表.c", "-x", "c", "-", "-lm"]}

def 验(版, 目录, 历, 场):
    预期 = []
    for 年 in range(1281, 1369):
        预期.extend(核月表(历, 年))
        数列 = 各月中氣(历, 年)
        实 = 历.置閏(年)
        核(len(实) == len(数列), f"{版} py {年} 月数")
        for 序, 数 in enumerate(数列, 1):
            月, 無, _, 含 = 实[序 - 1]
            核((月, len(含), 無) == (序, 数, 数 == 0), f"{版} py {年} 第{序}月")
            预期.append(f"{年} {序} {数} {int(数 == 0)}")
    for 语言, 代码 in 探针.items():
        器 = 场 / 语言
        subprocess.run([*编译[语言], "-o", 器], cwd=目录[语言], input=代码.encode(), check=True)
        实出 = subprocess.check_output([器]).decode().splitlines()
        核(len(实出) == len(预期), f"{版} {语言} 输出行数")
        for 甲, 乙 in zip(预期, 实出):
            核(甲 == 乙, f"{版} {语言} 预期 {甲}，实得 {乙}")
    print(f"✅ {版}四版 1281–1368 每版核 {88 * 13} 个月序和 {len(预期) - 88 * 13} 个具名月朔")

def 验道码(香炉, 原, 今, 场):
    # 只把合件的对拍年份扩展到全段。工作目录及试跑副本均在临时验场。
    for 名, 路, 历 in (("翻译体", "授时历dao/授時歷.dao", 原),
                       ("術文體", "授时历dao/術文體/授時歷.dao", 原),
                       ("手写体", "授时历dao/手写体/授時歷.dao", 原),
                       ("今修", "授时历今修/dao/授時歷今修.dao", 今)):
        年份 = list(range(1281, 1369))
        预期 = [(年, 月, int(bool(闰)), 分) for 年 in 年份
                for (闰, 月), 分 in 历.年内月朔(年).items()]
        文 = (根 / 路).read_text(encoding="utf-8")
        文, 处 = re.subn(r'(?m)^(召 "验年列" .*?反序列化 ")\[[0-9, ]+\]"$',
                       lambda 项: 项[1] + json.dumps(年份) + '"', 文)
        核(处 == 1, f"{名} 对拍验年入口有异")
        卷 = 场 / f"{名}.dao"
        卷.write_text(文, encoding="utf-8")
        环境 = os.environ.copy()
        环境.pop("DINGQUAN", None)
        结果 = subprocess.run([香炉, 卷], cwd=场, env=环境, capture_output=True, text=True)
        核(结果.returncode == 0, f"{名} 香炉退出 {结果.returncode} {结果.stderr[-500:]}")
        月列 = [行.split("\t")[1:] for 行 in 结果.stdout.splitlines() if 行.startswith("年内月朔\t")]
        核(len(月列) == len(预期), f"{名} 月朔数 {len(月列)}，预期 {len(预期)}")
        for 实, 期 in zip(月列, 预期):
            # 道码以分数恰算，打印到万分之一分。日界另取整比较，不能靠容差越过。
            核(len(实) == 4 and tuple(map(int, 实[:3])) == 期[:3]
               and abs(float(实[3]) - 期[3]) <= 0.000051
               and float(实[3]) // 历.日周 == 期[3] // 历.日周,
               f"{名} 月朔不合，实得 {实}，预期 {期}")
        print(f"✅ 道码{名} 1281–1368 共核 {len(月列)} 个具名月朔")

def 主验(香炉=None):
    原 = 载(根 / "授时历py/授時歷七章.py")
    今 = 载(根 / "授时历今修/py/授時歷今修.py")
    # 元史:7926–7927「閏四月」、5371–5372「十二月甲辰朔」。
    核(("閏", 4) in 原.年内月朔(1295), "元貞元年閏四月")
    for 年, 月, 期 in [(1284, 12, "甲辰"), (1282, 1, "壬戌"), (1283, 1, "丙辰")]:
        核(原.干支(原.年内月朔(年)["", 月] // 原.日周) == 期, f"{年} 年 {月} 月朔")
    for 年, 閏月, 月, 支 in [(1281,8,9,"癸亥"), (1289,10,11,"丙午"), (1290,0,2,"乙亥"),
                         (1292,6,7,"庚申"), (1303,5,5,"戊午"), (1314,3,3,"甲寅")]:
        表 = 原.年内月朔(年)
        核([月名 for 闰, 月名 in 表 if 闰] == ([閏月] if 閏月 else []), f"{年} 闰月")
        核(原.干支(表["閏" if 月 == 閏月 else "", 月] // 原.日周) == 支, f"{年} 朔支")
    # 直接按《元史》元史:23459–23466 的四段验。两次至点前后应取同组三差、符号相反。
    for 历 in (原, 今):
        for 函 in (历.盈縮差, 历.盈縮差_又術):
            for 至 in (0, 历.半歲周):
                左, 右 = 函(至 - 30 * 历.日周), 函(至 + 30 * 历.日周)
                核(左[1] != 右[1] and abs(左[0] - 右[0]) < 1e-9, "盈初縮末、縮初盈末取率")
    # 独立展开李勇等式(22)–(26)，含转中、初末两界。
    for 分 in (0, 31039.69, 20023.92, 81*820-1, 81*820, 84*820, 86*820, 120000, 137772):
        限 = min(分, 原.轉中 - 分) / 820
        差 = 0.11081575 - 0.0005815 * 限 - 0.00000975 * 限 * (限 - 1)
        增 = 差 if 分 < 81*820 else (-差 if 分 >= 86*820 else 0)
        for 偏, 号 in ((0, 1), (原.轉中, -1)):
            核(abs(原.朔弦望限行度(偏 + 分) - (1.0962 + 号 * 增)) < 1e-10, "逐限月行")
    核(abs(原.定朔(1282, 1, 弦望=True)[1]["經"] % 原.旬周 - 61553.5725) < 1e-6, "1282 年首弦")
    核(今.格里歷平均年日 == 365.2425, "格里历平均年")
    for 距 in (-100, -99, -20, -19, 0, 19, 20, 99, 100, 719):
        年 = 今.曆元 + 距
        消長 = (1 if 距 >= 0 else -1) * (abs(距) // 20) * 0.0162
        歲實 = 3652428.4984 - 消長
        核(abs(今.歲實於(距) - 歲實) < 1e-8 and abs(今.中積(年) - abs(距) * 歲實) < 1e-5, f"{年} 今修歲實")
        核(abs(今.歲差於(距) - (161.05 + 2 * 消長)) < 1e-8 and abs(今.周天分於(年) - (3652428.4984 + 161.05 + 消長)) < 1e-8, f"{年} 今修歲差")
    with tempfile.TemporaryDirectory() as 场:
        验("原文", {名: 根 / ("授时历" + 名) for 名 in 探针}, 原, Path(场))
        验("今修", {名: 根 / "授时历今修" / 名 for 名 in 探针}, 今, Path(场))
        if 香炉:
            验道码(香炉.resolve(), 原, 今, Path(场))

if __name__ == "__main__":
    参数 = argparse.ArgumentParser(description=__doc__)
    参数.add_argument("--香炉", type=Path, help="额外以指定的香炉核对原文三体与今修道码")
    主验(参数.parse_args().香炉)
