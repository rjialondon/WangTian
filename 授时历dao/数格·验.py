#!/usr/bin/env python3
"""同公式的精确分数数格验；不是天文外证，不改 Python、数表或 DAO 源。

用法：python3 数格·验.py；可用 XL=/绝对路径/香炉 指定现役炉。
实数字面依原文字读作分数，商余仍循 Python 向下取整；输出满半进一。
平方根以 Decimal 120 位近算并携近数标记；近数不得印成精确参考，
也不得经取整、比较或真假判断洗掉标记。当前主拍不印平方根派生量。
合件、炉出、炉讯、参考和差异只写临时验场，成功失败均保留以备复查。
完整行排序后核对数值及重复次数，不读浮点靶或登账；行序仍由各验.sh 把关。
"""
import ast as 語法
import contextlib as 上下文
import difflib as 差文
import io as 文流
import math as 算术
import os as 环境
import re as 正则
import subprocess as 子程
import sys as 系统
import tempfile as 暂存
import traceback as 追踪
from decimal import Decimal as 十进数, localcontext as 局部精度
from fractions import Fraction as 分数
from pathlib import Path as 路径

望天 = 路径(__file__).resolve().parents[1]


class 有理数(分数):
    def __new__(类, 实=0, 法=None, *, 近=False):
        if isinstance(实, float) or isinstance(法, float):
            raise TypeError("精确参考拒绝混入 float")
        自 = super().__new__(类, 实, 法)
        自.近 = 近 or getattr(实, "近", False)
        return 自

    def 验恰(自):
        if 自.近:
            raise ValueError("平方根近数进入精确输出或离开数值运算，不能授作恰值")

    def __neg__(自):
        return 有理数(super().__neg__(), 近=自.近)

    def __pos__(自):
        return 有理数(自, 近=自.近)

    def __abs__(自):
        return 有理数(super().__abs__(), 近=自.近)

    def __int__(自):
        自.验恰()
        return super().__trunc__()

    def __floor__(自):
        自.验恰()
        return super().__floor__()

    def __ceil__(自):
        自.验恰()
        return super().__ceil__()

    def __trunc__(自):
        自.验恰()
        return super().__trunc__()

    def __bool__(自):
        自.验恰()
        return bool(自.numerator)

    def __float__(自):
        raise TypeError("精确参考不得回退 float")

    def __round__(自, 位=None):
        if 位 is None:
            自.验恰()
            return super().__round__()
        return 有理数(super().__round__(位), 近=自.近)

    def __str__(自):
        自.验恰()
        if 自.denominator == 1:
            return str(自.numerator)
        raise ValueError("非整数参考须显明输出数位")

    def __repr__(自):
        自.验恰()
        return super().__repr__()

    def __format__(自, 格):
        自.验恰()
        if not 格:
            return str(自)
        式 = 正则.fullmatch(r"([+ -]?)(\d*)\.(\d+)f", 格)
        if not 式:
            raise ValueError("尚未审过的参考数格：" + 格)
        号, 宽, 位 = 式.groups()
        位 = int(位)
        商, 余 = divmod(abs(自.numerator) * 10 ** 位, 自.denominator)
        if 2 * 余 >= 自.denominator:
            商 += 1
        文 = str(商).rjust(位 + 1, "0")
        文 = 文[:-位] + "." + 文[-位:] if 位 else 文
        文 = ("-" if 自.numerator < 0 else 号 if 号 in ("+", " ") else "") + 文
        return 文.rjust(int(宽 or 0))


def 带标运算(名, 比较=False):
    def 运算(自, 他):
        近 = 自.近 or getattr(他, "近", False)
        if 比较 and 近:
            raise ValueError("平方根近数参与判断，精确参考须另审其影响")
        果 = getattr(super(有理数, 自), 名)(他)
        if 果 is NotImplemented or 比较:
            return 果
        return 有理数(果, 近=近)
    return 运算


for 口 in ("__add__", "__radd__", "__sub__", "__rsub__", "__mul__", "__rmul__",
           "__truediv__", "__rtruediv__", "__mod__", "__rmod__", "__pow__"):
    setattr(有理数, 口, 带标运算(口))
for 口 in ("__eq__", "__ne__", "__lt__", "__le__", "__gt__", "__ge__"):
    setattr(有理数, 口, 带标运算(口, True))


def 精数(值):
    return 值 if isinstance(值, 有理数) else 有理数(值)


def 精除(实, 法):
    return 精数(实) / 精数(法)


def 下商(实, 法):
    比 = 精除(实, 法)
    商 = 比.numerator // 比.denominator
    return 商 if isinstance(实, int) and isinstance(法, int) else 有理数(商, 近=比.近)


def 下余(实, 法):
    return 实 % 法 if isinstance(实, int) and isinstance(法, int) else 精数(实) - 精数(法) * 下商(实, 法)


def 精开方(值):
    值 = 精数(值)
    实, 法 = 算术.isqrt(值.numerator), 算术.isqrt(值.denominator)
    if 实 * 实 == 值.numerator and 法 * 法 == 值.denominator:
        return 有理数(实, 法, 近=值.近)
    with 局部精度() as 精度:
        精度.prec = 120
        return 有理数((十进数(值.numerator) / 十进数(值.denominator)).sqrt(), 近=True)


class 精算改写(語法.NodeTransformer):
    算口 = {語法.Div: "精除", 語法.FloorDiv: "下商", 語法.Mod: "下余"}

    def __init__(自, 源):
        自.行 = [行.encode("utf-8") for 行 in 源.splitlines(keepends=True)]

    def 召(自, 名, 参, 节):
        return 語法.copy_location(語法.Call(func=語法.Name(id=名, ctx=語法.Load()), args=参, keywords=[]), 节)

    def visit_Constant(自, 节):
        if isinstance(节.value, float):
            文 = 自.行[节.lineno - 1][节.col_offset:节.end_col_offset].decode("utf-8")
            return 自.召("精数", [語法.Constant(文.replace("_", ""))], 节)
        return 节

    def visit_BinOp(自, 节):
        自.generic_visit(节)
        口 = 自.算口.get(type(节.op))
        return 自.召(口, [节.left, 节.right], 节) if 口 else 节

    def visit_AugAssign(自, 节):
        自.generic_visit(节)
        口 = 自.算口.get(type(节.op))
        if not 口:
            return 节
        if not isinstance(节.target, 語法.Name):
            raise ValueError("尚未审过的复杂增量左值")
        果 = 自.召(口, [語法.Name(id=节.target.id, ctx=語法.Load()), 节.value], 节)
        return 語法.copy_location(語法.Assign(targets=[节.target], value=果), 节)

    def visit_Call(自, 节):
        自.generic_visit(节)
        口 = None
        if isinstance(节.func, 語法.Name) and 节.func.id == "float":
            口 = "精数"
        elif isinstance(节.func, 語法.Attribute):
            if 节.func.attr == "exec_module":
                口 = "精装"
            elif isinstance(节.func.value, 語法.Name) and 节.func.value.id == "math" and 节.func.attr == "sqrt":
                口 = "精开方"
        if 口:
            节.func = 語法.copy_location(語法.Name(id=口, ctx=語法.Load()), 节.func)
        return 节


def 取参考(入口, 今修):
    def 编(件):
        源 = 件.read_text(encoding="utf-8")
        树 = 精算改写(源).visit(語法.parse(源, filename=str(件)))
        語法.fix_missing_locations(树)
        if any(isinstance(节, 語法.Constant) and isinstance(节.value, float) for 节 in 語法.walk(树)):
            raise ValueError("改写后仍有 float 字面")
        return compile(树, str(件), "exec")

    def 精装(模块):
        件 = 路径(模块.__spec__.origin).resolve()
        if not 件.is_relative_to(望天):
            raise ValueError("动态源码越出望天：" + str(件))
        模块.__dict__.update(底)
        exec(编(件), 模块.__dict__)

    底 = dict(精数=精数, 精除=精除, 下商=下商, 下余=下余, 精开方=精开方, 精装=精装)
    域 = dict(底, __file__=str(入口), __name__="数格参考")
    出 = 文流.StringIO()
    with 上下文.redirect_stdout(出):
        exec(编(入口), 域)
        if 今修:
            域["主"]()
    return 出.getvalue()


def 主():
    # 寻香炉之序同四验器：XL 所指 → PATH 中之「香炉」→ 仓内已解之成品（sh 香炉成品/取.sh）
    import platform as 平台, shutil as 寻器
    台 = {("Darwin", "arm64"): "macos-arm64", ("Linux", "aarch64"): "linux-arm64", ("Linux", "arm64"): "linux-arm64", ("Linux", "x86_64"): "linux-x86_64", ("Linux", "amd64"): "linux-x86_64"}.get((平台.system(), 平台.machine()), "无")
    候 = 环境.environ.get("XL") or 寻器.which("香炉") or str(望天 / "香炉成品" / "解" / f"香炉-{台}" / "香炉")
    炉 = 路径(候).expanduser().resolve()
    if not 炉.is_file() or not 环境.access(炉, 环境.X_OK):
        print("〔未见香炉〕取法三：XL=/路径/香炉；或置香炉于 PATH；或于仓根 sh 香炉成品/取.sh 解开随仓之成品。", file=系统.stderr)
        return 2
    验场 = 路径(暂存.mkdtemp(prefix="望天数格-"))
    print(f"（数格验场：{验场}）", flush=True)
    验境 = dict(环境.environ)
    验境.pop("DINGQUAN", None)  # 按普通卷验，不继承调用者的鼎权档。

    def 跑(命令, 出名, 讯名):
        with (验场 / 出名).open("w", encoding="utf-8") as 出, (验场 / 讯名).open("w", encoding="utf-8") as 讯:
            果 = 子程.run(命令, cwd=验场, stdout=出, stderr=讯, env=验境)
        if 果.returncode:
            print(f"❗ {讯名} 退出 {果.returncode}；证物见 {验场}", file=系统.stderr)
            raise SystemExit(果.returncode if 果.returncode > 0 else 128 - 果.returncode)

    try:
        for 名, 入口, 今修, 行数 in [("原文", 望天 / "授时历cpp/对拍·取py.py", False, 560),
                                    ("今修", 望天 / "授时历今修/py/对拍.py", True, 538)]:
            文 = 取参考(入口, 今修)
            (验场 / f"{名}.参考.tsv").write_text(文, encoding="utf-8")
            if len(文.splitlines()) != 行数:
                raise ValueError(f"{名}参考行数不为 {行数}；若增删拍例须先审其范围")
        for 名, 分支, 靶名 in [("翻译", "授时历dao", "原文"), ("术文", "授时历dao/術文體", "原文"),
                              ("手写", "授时历dao/手写体", "原文"), ("今修", "授时历今修/dao", "今修")]:
            合件 = 验场 / f"{名}.dao"
            跑([系统.executable, "-B", str(望天 / 分支 / "合.py"), "--出", str(合件)], f"{名}.合出", f"{名}.合讯")
            跑([str(炉), str(合件)], f"{名}.实出.tsv", f"{名}.炉讯")
            靶, 实 = 验场 / f"{靶名}.参考.tsv", 验场 / f"{名}.实出.tsv"
            参考行 = sorted(靶.read_text(encoding="utf-8").splitlines(keepends=True))
            实出行 = sorted(实.read_text(encoding="utf-8").splitlines(keepends=True))
            if 参考行 != 实出行:
                差 = "".join(差文.unified_diff(参考行, 实出行, fromfile=靶.name, tofile=实.name))
                (验场 / f"{名}.差").write_text(差, encoding="utf-8")
                raise ValueError(f"{名}与精确参考不合；见 {验场 / (名 + '.差')}")
            print(f"✅ {名} {len(参考行)} 行，全行数值及重复次数与精确分数半进参考同")
    except Exception as 异:
        (验场 / "验器讯").write_text(追踪.format_exc(), encoding="utf-8")
        print(f"❗ {异}；验器讯与证物保留于 {验场}", file=系统.stderr)
        return 1
    return 0


if __name__ == "__main__":
    系统.exit(主())
