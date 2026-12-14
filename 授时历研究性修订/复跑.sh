#!/bin/sh
# 自检和五版对照只读旧卷，临时产物留在系统临时目录。
set -eu
cd "$(dirname "$0")"
if [ "${1-}" != "--仅验气" ]; then
python3 -B 自检.py
python3 -B 验五版.py
python3 -B - <<'PY'
from pathlib import Path
import subprocess, sys
新 = subprocess.check_output([sys.executable, "-B", "对照.py"], text=True)
if 新 != Path("外证/对照回执.txt").read_text(encoding="utf-8"):
    raise SystemExit("对照有变，请核查逐项差值")
print("星历、史料对照与随版回执一致")
PY
fi

# 单独核对验气，不调用外证星历。重建表和页面只写临时副本。
python3 -B 验气/校验.py --元史 ../藏经阁/房/礼部/元史.md
python3 -B 验气/验选日.py
python3 -B 验气/验省式.py
python3 -B 验气/验换法.py
python3 -B - <<'PY'
from pathlib import Path
import hashlib, shutil, subprocess, sys, tempfile

卷 = Path("验气")
清单 = (卷 / "校验.sha256").read_text(encoding="utf-8").splitlines()

def 核验(根):
    for 行 in 清单:
        印, 名 = 行.split("  ", 1)
        if hashlib.sha256((根 / 名).read_bytes()).hexdigest() != 印:
            raise SystemExit(f"验气校验不符，见 {根 / 名}")

核验(卷)
with tempfile.TemporaryDirectory(prefix="wangtian-yanqi-") as 场:
    副本 = Path(场) / "验气"
    shutil.copytree(卷, 副本, ignore=shutil.ignore_patterns("验算", "望天·验气.html", "选日·六式.html", "省式·同刻.html", "换法·试误.html", "__pycache__"))
    for 命令 in (["复算.py", "--全验"], ["制图.py"], ["六式.py"], ["选日制图.py"], ["省式.py"], ["省式制图.py"],
               ["换法.py"], ["换法排查.py"], ["换法制图.py"]):
        subprocess.run([sys.executable, "-B", *命令], cwd=副本, check=True)
    核验(副本)
print("验气全验通过，复建各表与交互页均与随版一致")
PY
