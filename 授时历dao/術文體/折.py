# 折：不动语言之折叠 —— 数表成段（反序列化）· 连取之项成一涣 · 只为拆开而立之接果省之
# 用法：python3 折.py 源目录 出目录        （源、出皆含 片/*.dao；只折 片/ 下之件）
#   折後须过二关：sh 验.sh（471 行同靶）· python3 原句·查.py（原句仍在、仍依序）
import os, re, sys, json

字面 = re.compile(r'^-?\d+(?:\.\d+)?$|^"(?:[^"\\]|\\.)*"$')

def 分注(l):
    """一行 → (码, 注)；注係 ' # ' 之後者。"""
    if " # " in l:
        a, b = l.split(" # ", 1)
        return a.rstrip(), b.strip()
    return l.rstrip(), ""

def 合注(注们):
    """数行之注合为一：引句以「…」连之；本观之按（〔起）另起注行。"""
    引 = [z for z in 注们 if z and not z.startswith("〔") and not z.startswith("↻")]
    按 = [z for z in 注们 if z and (z.startswith("〔") or z.startswith("↻"))]
    return ("…".join(引) if 引 else ""), 按

def 值(tok):
    """字面 → JSON 之片：数照其字（保其整浮），串去 dao 之引号而以 JSON 重书。"""
    if tok.startswith('"'):
        return json.dumps(tok[1:-1], ensure_ascii=False)
    return tok

def dao串(js):
    return '"' + js.replace("\\", "\\\\").replace('"', '\\"') + '"'

def 词(s):
    """切一行之码为词（尊引号）。"""
    return re.findall(r'"(?:[^"\\]|\\.)*"|\S+', s)

def 折表(行):
    """小畜 "X" ＋ 连三以上 小畜 "X" 字面 → 震 "X" 【山火贲卦】 反序列化 "[…]"；
       小畜 "T" ＋ 连三以上（益 "成列N" 皆字面 ／ 小畜 "T" __果__）→ 嵌套之列。"""
    出 = []; i = 0
    while i < len(行):
        码, 注 = 分注(行[i]); 缩 = re.match(r"\s*", 行[i]).group(0)
        m = re.fullmatch(r'\s*小畜 "([^"]+)"', 码)
        if m:
            名 = m.group(1)
            # 甲：平列
            j = i + 1; 值们 = []; 注们 = [注]
            while j < len(行):
                c, z = 分注(行[j]); w = 词(c.strip())
                if len(w) == 3 and w[0] == "小畜" and w[1] == f'"{名}"' and 字面.match(w[2]):
                    值们.append(值(w[2])); 注们.append(z); j += 1
                else: break
            if len(值们) >= 3:
                引, 按 = 合注(注们)
                for b in 按: 出.append(f"{缩}# {b}")
                l = f'{缩}震 "{名}" 【山火贲卦】 反序列化 {dao串("[" + ", ".join(值们) + "]")}'
                出.append(l + (f"    # {引}" if 引 else "")); i = j; continue
            # 乙：成列之行
            j = i + 1; 行们 = []; 注们 = [注]
            while j + 1 < len(行):
                c1, z1 = 分注(行[j]); c2, z2 = 分注(行[j + 1])
                w1 = 词(c1.strip()); w2 = 词(c2.strip())
                if (len(w1) >= 3 and w1[0] == "益" and re.fullmatch(r'"成列[二三四五六七八]"', w1[1])
                        and all(字面.match(t) for t in w1[2:])
                        and w2 == ["小畜", f'"{名}"', "__果__"]):
                    行们.append("[" + ", ".join(值(t) for t in w1[2:]) + "]"); 注们 += [z1, z2]; j += 2
                else: break
            if len(行们) >= 3:
                引, 按 = 合注(注们)
                for b in 按: 出.append(f"{缩}# {b}")
                l = f'{缩}震 "{名}" 【山火贲卦】 反序列化 {dao串("[" + ", ".join(行们) + "]")}'
                出.append(l + (f"    # {引}" if 引 else "")); i = j; continue
        出.append(行[i]); i += 1
    return 出

def 折项(行):
    """连续 震 "a" 【巽为风卦】 项 L 0／1／2… → 震 "散散" 【巽为风卦】 涣 L "a" "b" …；
       其前一行若係 乾 "L" __果__ 而 L 他处不再用，则径涣 __果__ 并省此行。"""
    出 = []; i = 0
    pat = re.compile(r'(\s*)震 "([^"]+)" 【巽为风卦】 项 (\S+) (\d+)$')
    while i < len(行):
        码, 注 = 分注(行[i]); m = pat.fullmatch(码)
        if m and m.group(4) == "0":
            缩, 列 = m.group(1), m.group(3); 名们 = [m.group(2)]; 注们 = [注]; j = i + 1
            while j < len(行):
                c, z = 分注(行[j]); n = pat.fullmatch(c)
                if n and n.group(3) == 列 and n.group(4) == str(len(名们)) and n.group(1) == 缩:
                    名们.append(n.group(2)); 注们.append(z); j += 1
                else: break
            if len(名们) >= 2 and 列 not in 名们:
                源 = 列
                if 出 and re.fullmatch(rf'\s*乾 "{re.escape(列)}" __果__', 分注(出[-1])[0]) and not 分注(出[-1])[1]:
                    余 = "\n".join(行[j:])
                    # 直至下一个顶格之 益（下一函）为止，看 L 还用不用
                    k = re.search(r'(?m)^益 "', 余); 段 = 余[:k.start()] if k else 余
                    if not re.search(rf'(?<![^\s"【]){re.escape(列)}(?![^\s"】])', 段):
                        出.pop(); 源 = "__果__"
                引, 按 = 合注(注们)
                for b in 按: 出.append(f"{缩}# {b}")
                l = f'{缩}震 "散散" 【巽为风卦】 涣 {源} ' + " ".join(f'"{x}"' for x in 名们)
                出.append(l + (f"    # {引}" if 引 else "")); i = j; continue
        出.append(行[i]); i += 1
    return 出

if __name__ == "__main__":
    源, 出目 = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.join(出目, "片"), exist_ok=True)
    前 = 后 = 0
    for f in sorted(os.listdir(os.path.join(源, "片"))):
        if not f.endswith(".dao"): continue
        行 = open(os.path.join(源, "片", f), encoding="utf-8").read().rstrip("\n").split("\n")
        新 = 折项(折表(行))
        前 += len(行); 后 += len(新)
        open(os.path.join(出目, "片", f), "w", encoding="utf-8").write("\n".join(新) + "\n")
    print(f"片之总行 {前} → {后}")
