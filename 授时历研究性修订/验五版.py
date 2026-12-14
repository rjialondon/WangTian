"""一份参数、七个方案、五种实现。所有临时源码、编译物和香炉工作文件都在临时目录。"""
import argparse
from dataclasses import astuple
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile

from 定数 import 样本
from 对照 import 史料
from 岁实消长 import 推冬至, 诸法

根 = Path(__file__).resolve().parent


def 找香炉(仓):
    指定 = os.environ.get("XL") or shutil.which("香炉")
    if 指定:
        器 = Path(指定).resolve()
    else:
        机型 = {("Darwin", "arm64"): "macos-arm64", ("Linux", "x86_64"): "linux-x86_64",
              ("Linux", "aarch64"): "linux-arm64", ("Linux", "arm64"): "linux-arm64"}
        平台 = 机型.get((platform.system(), platform.machine()), "未知")
        器 = 仓 / "香炉成品" / "解" / ("香炉-" + 平台) / "香炉"
    if not 器.is_file() or not os.access(器, os.X_OK):
        raise SystemExit("未验道码。请指定 XL 或按仓内香炉成品说明解包。")
    return 器


def 器试卷(语言, 年文, 数表):
    档文 = ",".join("{" + 行 + "}" for 行 in 数表)
    if 语言 == "c":
        return r'''
#include <stdio.h>
#include "歲實消長.h"
int main(void) {
    const int 年表[] = {年文};
    const 歲法 诸法[] = {档文, 研究};
    冬至 数;
    if (推冬至(-2721, 研究, &数) || 推冬至(5281, 研究, &数)) return 1;
    for (size_t 档 = 0; 档 < sizeof 诸法 / sizeof *诸法; 档++)
        for (size_t 序 = 0; 序 < sizeof 年表 / sizeof *年表; 序++) {
            if (!推冬至(年表[序], 诸法[档], &数)) return 1;
            printf("%lld\t%lld\t%lld\t%lld\t%lld\t%lld\t%lld\n",
                   (long long)数.平積, (long long)数.消長, (long long)数.時差, (long long)数.總積,
                   (long long)数.日序, (long long)数.日內, (long long)数.後一年長);
        }
}
'''.replace("年文", 年文).replace("档文", 档文)
    if 语言 == "cpp":
        return r'''
#include <iostream>
#include "歲實消長.hpp"
using namespace 望天;
int main() {
    const int 年表[] = {年文};
    const 歲法 诸法[] = {档文, 研究};
    static_assert(!推冬至(-2721) && !推冬至(5281));
    for (auto 法 : 诸法)
        for (auto 年 : 年表) {
            const auto 数 = 推冬至(年, 法).value();
            std::cout << 数.平積 << '\t' << 数.消長 << '\t' << 数.時差 << '\t' << 数.總積
                      << '\t' << 数.日序 << '\t' << 数.日內 << '\t' << 数.後一年長 << '\n';
        }
}
'''.replace("年文", 年文).replace("档文", 档文)
    字段 = "氣應 歲實 階距 階量 二次 差常 差斜 差曲".split()
    档文 = ",".join("歲法{" + ",".join(f"{名}:{值}" for 名, 值 in zip(字段, 行.split(","))) + "}"
                 for 行 in 数表)
    return r'''
#[path = "歲實消長.rs"] mod 歲實消長;
use 歲實消長::*;
fn main() {
    assert!(研究.推冬至(-2721).is_none() && 研究.推冬至(5281).is_none());
    for 法 in [档文, 研究] {
        for 年 in [年文] {
            let 数 = 法.推冬至(年).unwrap();
            println!("{}\t{}\t{}\t{}\t{}\t{}\t{}", 数.平積, 数.消長, 数.時差, 数.總積,
                     数.日序, 数.日內, 数.後一年長);
        }
    }
}
'''.replace("年文", 年文).replace("档文", 档文)


def 道码试卷(年文, 数表):
    码 = (根 / "dao" / "歲實消長.dao").read_text(encoding="utf-8").rstrip()
    if not 码.startswith("震 卷首 展") or not 码.endswith("艮 卷终"):
        raise ValueError("卷首或卷终不合")
    档文 = ",".join("[" + 行 + "]" for 行 in 数表)
    试卷 = r'''
召 "年表" 【山火贲卦】 反序列化 "[年文]"
召 "法表" 【山火贲卦】 反序列化 "[档文]"
召 研究
小畜 "法表" 研究
巽 法表 "某法" {
    巽 年表 "某年" {
        召 推冬至 某年 某法 = "平積" "消長" "時差" "總積" "日序" "日內" "後一年長"
        召 "一行" 【离为火卦】 拼 平積 "\t" 消長 "\t" 時差 "\t" 總積 "\t" 日序 "\t" 日內 "\t" 後一年長
        兑 一行
    }
}
艮 卷终
'''
    return 码[:-len("艮 卷终")] + 试卷.replace("年文", 年文).replace("档文", 档文)


def 验(仓):
    器 = 找香炉(仓)
    年表 = sorted(set(样本()) | {年 for 年, *_ in 史料(仓)} |
                {-2720, -721, -720, -719, 0, 1280, 2026, 5280} |
                {1280 + 向 * 距 + 偏 for 距 in (100, 200, 1000, 2000)
                 for 向 in (1, -1) for 偏 in (-1, 0, 1)})
    年文 = ",".join(map(str, 年表))
    档表 = list(诸法)
    # 六个对照从共用参数表传入，各版自己的研究定数另验。
    数表 = [",".join(map(str, astuple(法))) for 名, 法 in 诸法.items() if 名 != "研究"]
    标准 = ["\t".join(map(str, astuple(推冬至(年, 法)))) for 法 in 诸法.values() for 年 in 年表]
    print(f"Python 基准，{len(年表)} 年 × {len(档表)} 案 × 7 项。香炉 {器}")
    with tempfile.TemporaryDirectory(prefix="wangtian-") as 地:
        场 = Path(地)
        for 语言, 命令, 后缀 in (("rust", ["rustc", "--edition=2021"], "rs"),
                            ("c", ["cc", "-std=c11"], "c"),
                            ("cpp", ["c++", "-std=c++17"], "cpp"),
                            ("dao", [], "dao")):
            卷 = 场 / ("check." + 后缀)
            if 语言 == "dao":
                卷.write_text(道码试卷(年文, 数表), encoding="utf-8")
                执行 = [器, 卷]
            else:
                卷.write_text(器试卷(语言, 年文, 数表), encoding="utf-8")
                if 语言 == "rust":
                    shutil.copyfile(根 / "rust" / "歲實消長.rs", 场 / "歲實消長.rs")
                else:
                    命令.extend(["-I", 根 / 语言, "-Wall", "-Wextra", "-Werror"])
                执行 = [场 / 语言]
                subprocess.run([*命令, 卷, "-o", *执行], cwd=场, check=True)
            行表 = subprocess.check_output(执行, cwd=场, text=True).splitlines()
            if len(行表) != len(标准):
                raise SystemExit(f"{语言} 行数 {len(行表)}，预期 {len(标准)}")
            for 序, (行, 靶) in enumerate(zip(行表, 标准)):
                if 行 != 靶:
                    档, 位 = divmod(序, len(年表))
                    raise SystemExit(f"{语言} {档表[档]} 冬至年 {年表[位]}\n实得 {行}\n预期 {靶}")
            print(语言, len(行表), "行全同")


if __name__ == "__main__":
    命令 = argparse.ArgumentParser(description=__doc__)
    命令.add_argument("--仓", type=Path, default=根.parent)
    验(命令.parse_args().仓.resolve())
