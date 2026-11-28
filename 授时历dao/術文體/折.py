# 折：以现役「小畜一句收多值」合并连续字面项；保留初立、召益接果和逐项取值
# 用法：python3 折.py 源目录 出目录        （源、出皆含 片/*.dao；只折 片/ 下之件）
#   折後须过二关：sh 验.sh（470 行同靶＋1 行恰算登账）· python3 原句·查.py（原句仍在、仍依序）
import os, re, sys

字面 = re.compile(r'^-?\d+(?:\.\d+)?$|^"(?:[^"\\]|\\.)*"$')

def 分注(l):
    """一行 → (码, 注)；只认引号外之 #，串内井号与转义照原文。"""
    串中 = 转义 = False
    for i, c in enumerate(l):
        if 串中:
            if 转义: 转义 = False
            elif c == "\\": 转义 = True
            elif c == '"': 串中 = False
        elif c == '"': 串中 = True
        elif c == "#": return l[:i].rstrip(), l[i + 1:].strip()
    return l.rstrip(), ""

def 合注(注们):
    """数行之注合为一：引句以「…」连之；本观之按（〔起）另起注行。"""
    引 = [z for z in 注们 if z and not z.startswith("〔") and not z.startswith("↻")]
    按 = [z for z in 注们 if z and (z.startswith("〔") or z.startswith("↻"))]
    return ("…".join(引) if 引 else ""), 按

def 词(s):
    """切一行之码为词（尊引号）。"""
    return re.findall(r'"(?:[^"\\]|\\.)*"|\S+', s)

def 折表(行):
    """保留 小畜 "X" 初立，将其后至少三个同缩进的字面追加合为一句。

    字面原样搬运，不经 JSON 重解，故整分之形、串之转义不变。
    只折普通名的静态表；全标的逐次写入照留。
    不折召成列：益名或显式接名的果仍须留给后句。
    逐项必取之句照留：取不到须停，不换取项顺序或接果名，也不另造暂名覆写调用者的名。
    """
    出 = []; i = 0
    while i < len(行):
        码, _ = 分注(行[i]); 缩 = re.match(r"\s*", 行[i]).group(0)
        m = re.fullmatch(r'\s*小畜 "([^"]+)"', 码)
        if m and not m.group(1).startswith("全·"):
            名 = m.group(1)
            j = i + 1; 值们 = []; 注们 = []
            while j < len(行):
                c, z = 分注(行[j]); w = 词(c.strip())
                if (re.match(r"\s*", 行[j]).group(0) == 缩
                        and len(w) == 3 and w[:2] == ["小畜", f'"{名}"']
                        and 字面.fullmatch(w[2])):
                    值们.append(w[2]); 注们.append(z); j += 1
                else: break
            if len(值们) >= 3:
                # 初立仍独立在原处；不能换成震覆写而吞掉重复初立之错。
                出.append(行[i])
                引, 按 = 合注(注们)
                for b in 按: 出.append(f"{缩}# {b}")
                l = f'{缩}小畜 "{名}" ' + " ".join(值们)
                出.append(l + (f"    # {引}" if 引 else "")); i = j; continue
        出.append(行[i]); i += 1
    return 出

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("用法：python3 折.py 源目录 出目录   （源、出皆含 片/*.dao；只折 片/ 下之件）")
    源, 出目 = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.join(出目, "片"), exist_ok=True)
    前 = 后 = 0
    for f in sorted(os.listdir(os.path.join(源, "片"))):
        if not f.endswith(".dao"): continue
        行 = open(os.path.join(源, "片", f), encoding="utf-8").read().rstrip("\n").split("\n")
        新 = 折表(行)
        前 += len(行); 后 += len(新)
        open(os.path.join(出目, "片", f), "w", encoding="utf-8").write("\n".join(新) + "\n")
    print(f"片之总行 {前} → {后}")
