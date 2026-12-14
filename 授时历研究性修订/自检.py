"""只读核对两版旧程序、史料、历元、消长边界、外证分组与残差。"""
import contextlib
import importlib.util
import io
import hashlib
import sys
import unittest
from dataclasses import replace
from pathlib import Path

sys.dont_write_bytecode = True
from 定数 import 分组, 定数, 样本, 读冬至
from 对照 import 史料, 残差, 载刻差
from 岁实消长 import 分格, 日周, 推冬至, 甲子表, 诸法

仓 = Path(__file__).resolve().parent.parent
if len(sys.argv) == 3 and sys.argv[1] == "--仓":
    仓 = Path(sys.argv[2]).resolve()
    del sys.argv[1:]


def 载入(路径):
    说明 = importlib.util.spec_from_file_location("旧版", 仓 / 路径)
    模块 = importlib.util.module_from_spec(说明)
    with contextlib.redirect_stdout(io.StringIO()):
        说明.loader.exec_module(模块)
    return 模块


class 冬至检验(unittest.TestCase):
    def test_原版今修逐年对照(self):
        原 = 载入("授时历py/授時歷七章.py")
        今 = 载入("授时历今修/py/授時歷今修.py")
        for 名, 旧, 档 in (("原文", 原, "原文"), ("千年", 原, "新勘"),
                          ("无消长", 原, "無消長"), ("今修", 今, None)):
            for 年 in range(-883, 2027):
                数 = 推冬至(年, 诸法[名])
                日, 分 = 旧.天正冬至(年 + 1, 档)
                差 = 数.日序 * 10000 + 数.日内 / 分格 - (日 * 10000 + 分)
                self.assertLess(abs((差 + 300000) % 600000 - 300000), .000005, (名, 年))
                self.assertLess(abs(abs(数.平积 + 数.消长) / 分格 - 旧.中積(年 + 1, 档)),
                                .000005, (名, 年))

    def test_历元与朱载堉例(self):
        元 = 推冬至(1280, 诸法["原文"])
        self.assertEqual((元.日序, 元.日内), (55, 600 * 分格))
        for 名, 期 in [("原文", 365444400000000), ("千年", 365442600000000),
                      ("原率连续", 365246499000000)]:
            self.assertEqual(推冬至(-720, 诸法[名]).后一年长, 期)
        self.assertEqual(推冬至(-720, 诸法["原文"]).日序, 6)
        self.assertEqual(推冬至(-719, 诸法["原文"]).日内, 5044 * 分格)

    def test_双向阶跃与连续曲率(self):
        for 年 in range(-2720, 5281):
            for 名, 连 in [("原文", "原率连续"), ("今修", "今率连续")]:
                if (年 - 1280) % 100 == 0:
                    self.assertEqual(推冬至(年, 诸法[名]).总积, 推冬至(年, 诸法[连]).总积)
            for 名 in ("原率连续", "今率连续", "研究"):
                法 = 诸法[名]
                数 = 推冬至(年, 法)
                self.assertTrue(0 <= 数.日序 < 60 and 0 <= 数.日内 < 日周)
                self.assertEqual(数.后一年长, 法.岁实 - 法.差斜 + (法.二次 - 法.差曲) * (2 * (年-1280) + 1))
        for 年 in (-2721, 5281, 1280.5):
            with self.assertRaises(ValueError):
                推冬至(年)
        with self.assertRaises(ValueError):
            推冬至(1280, replace(诸法["原文"], 阶距=-1))

    def test_历议载历日与刻(self):
        靶 = 史料(仓)
        for 名, 半刻内 in (("原文", 25), ("原率连续", 6)):
            差列 = []
            for 年, 载历, 刻, _ in 靶:
                数 = 推冬至(年, 诸法[名])
                self.assertEqual(甲子表[数.日序], 载历, (名, 年))
                差列.append(abs(载刻差(数, 载历, 刻)))
            self.assertEqual(sum(差 < .5 for 差 in 差列), 半刻内)

    def test_星历快照(self):
        数据 = Path(__file__).resolve().parent / "外证" / "冬至.tsv"
        指纹 = hashlib.sha256(数据.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        self.assertEqual(指纹, "681d00f04daf03ba79d84a1fe6de437c7cce30ea3f2bcc012f46a996d23dde68")

    def test_时标分解与留验隔离(self):
        表 = 读冬至()
        训练 = {年: 表[年] for 年 in 样本() if 分组(年) == "定数"}
        self.assertEqual((len(训练), len(表) - len(训练)), (110, 156))
        self.assertEqual(定数(训练), 定数(表))
        法 = 诸法["研究"]
        self.assertEqual(定数(表), ((法.气应, 法.岁实, 法.二次), (法.差常, 法.差斜, 法.差曲)))
        for 年, 参考 in 表.items():
            地方差, 动力差, 时差误差 = 残差(年, 参考, "研究")
            self.assertEqual(地方差, 动力差 - 时差误差)


if __name__ == "__main__":
    unittest.main(verbosity=2)
