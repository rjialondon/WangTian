"""望天 · 己卯冬验气。只用标准库。模型不读取星历、古影、报刻或相对至日序。"""
import csv
from fractions import Fraction as 分
from collections import defaultdict
from itertools import product
from pathlib import Path

材料 = Path(__file__).resolve().parent / '材料'
干支 = tuple('甲乙丙丁戊己庚辛壬癸'[i % 10] + '子丑寅卯辰巳午未申酉戌亥'[i % 12] for i in range(60))

def 读表(文件):
    with Path(文件).open(encoding='utf-8-sig', newline='') as 流:
        return list(csv.reader(流, delimiter='\t'))[1:]

def 读测日(文件):
    记录 = {}
    for 号, 月, 日, 名, *_ in 读表(文件):
        if int(号) in 记录 or 名 not in 干支 or not (9 <= int(月) <= 13 and 1 <= int(日) <= 30):
            raise ValueError('检查日期、干支与重复编号')
        记录[int(号)] = (int(月), int(日), 名)
    return 记录

def 读配对(文件=材料/'配对.tsv'):
    return [tuple(map(int, 行[1:5])) for 行 in 读表(文件)]

def 历序(记录):
    """假定九月至次正月之间无闰月，枚举四个月的大小与九月朔干支。"""
    for 月长 in product((29, 30), repeat=4):
        if any(月 < 13 and 日 > 月长[月-9] for 月, 日, _ in 记录.values()):
            continue
        日序 = {号: sum(月长[:月-9]) + 日 - 1 for 号, (月, 日, _) in 记录.items()}
        朔候选 = {(干支.index(名) - 日序[号]) % 60 for 号, (_, _, 名) in 记录.items()}
        if len(朔候选) == 1:
            yield 月长, 朔候选.pop(), 日序

def 还日(日序, 月长, 朔):
    if not 0 <= 日序 <= sum(月长):
        raise ValueError('超出九月朔至次正月朔的范围')
    日 = 日序
    for 月, 长 in enumerate((*月长, 1), 9):
        if 日 < 长:
            return 月, 日 + 1, 干支[(朔 + 日序) % 60]
        日 -= 长

def 日期字(历日):
    月, 日, 名 = 历日
    数 = '〇一二三四五六七八九'
    日名 = ('初' + 数[日] if 日 < 10 else '初十' if 日 == 10 else
          ('十' if 日 < 20 else '二十' if 日 < 30 else '三十') + (数[日%10] if 日%10 else ''))
    return ('九月','十月','十一月','十二月','次年正月')[月-9] + 日名 + 名

def 核中点(配对, 日序):
    """先计算每式自己的中点，不预设同中点。九月初一夜半为0。"""
    结果 = []
    for a,b,c,d in 配对:
        if 日序[b] <= 日序[a] or 日序[d] - 日序[c] != 1:
            raise ValueError(f'前后或相邻日约束破裂 {a,b,c,d}')
        结果.append(分(日序[a] + 日序[b] + 1, 2))
    return 结果

class 配日:
    """按给定配对图解 d[a]+d[b]=K 及 d[d]-d[c]=1。仅日差方向已知。
    每个连通组内的日期可写成 u+偏移 或 K-u+偏移。u 每组各异。
    这是对己卯冬结构的条件复原。任一环不相容即拒绝套用。
    """
    def __init__(self, 配对):
        邻 = defaultdict(list)
        for a,b,c,d in 配对:
            邻[a].append((b, -1, 0))
            邻[b].append((a, -1, 0))
            邻[c].append((d, 1, 1))
            邻[d].append((c, 1, -1))
        self.坐标 = {}
        self.组 = []
        for 首 in sorted(邻):
            if 首 in self.坐标:
                continue
            组号 = len(self.组)
            栈 = [(首, 1, 0)]
            两侧 = {1:[], -1:[]}
            while 栈:
                号,向,距 = 栈.pop()
                项 = (组号,向,距)
                if 号 in self.坐标:
                    if self.坐标[号] != 项:
                        raise ValueError('配对、相邻方向或共同中心假设不相容')
                    continue
                self.坐标[号] = 项
                两侧[向].append(号)
                for j,s,t in 邻[号]:
                    栈.append((j, 向*s, 距*s+t))
            self.组.append(tuple(sorted(侧) for 侧 in 两侧.values()))

    def 复原(self, 锚):
        值 = {}
        for 号,序 in 锚.items():
            g,s,b = self.坐标[号]
            x = 序-b
            if 值.setdefault((g,s),x) != x:
                raise ValueError('同组固定日距不符')
        候选 = {值[g,1]+值[g,-1] for g in range(len(self.组)) if (g,1) in 值 and (g,-1) in 值}
        if len(候选) != 1:
            raise ValueError('日序和不唯一或相互矛盾')
        K = 候选.pop()
        if any((g,1) not in 值 and (g,-1) not in 值 for g in range(len(self.组))):
            raise ValueError('存在无锚点的日期组')
        for (g,s),x in list(值.items()):
            值[g,-s] = K-x
        return K, {号: 值[g,s]+b for 号,(g,s,b) in self.坐标.items()}

    def 最小选法(self):
        # 每组至少1笔，至少一组两侧各1笔，才可能确定 K。
        for i,(左,右) in enumerate(self.组):
            余 = [a+b for j,(a,b) in enumerate(self.组) if i != j]
            for 选 in product(左,右,*余):
                yield tuple(sorted(选))

    def 找单差(self, 收到):
        """假定一处日序错，逐笔剔除后重建。无真值输入。"""
        for i in 收到:
            try:
                _,复 = self.复原({k:v for k,v in 收到.items() if k != i})
            except ValueError:
                continue
            if 复[i] != 收到[i]:
                yield i,复[i]

def 由测日重建(记录, 配对):
    图 = 配日(配对)
    候选 = list(历序(记录))
    if len(候选) != 1:
        raise ValueError(f'单凭给定历日有 {len(候选)} 种月序，须先解决月序')
    长, 朔, 锚 = 候选[0]
    K, 复 = 图.复原(锚)
    中点 = 分(K+1,2)
    if set(核中点(配对,复)) != {中点} or len(set(复.values())) != len(复):
        raise ValueError('不符合本组的配日条件')
    return 长, 朔, 复, 中点

def 取商(商,法):
    if 法 == '留余':
        return 商
    if 法 == '截商':
        return 分(int(商))
    if 法 == '近商':
        return 分(int(商 + 分(1,2)))
    raise ValueError('请用留余、截商或近商')

def 推至(配对, 日序, 影, 法='留余'):
    """适用相距一日为法、减商折半的这类推至式。返回相对纪日零点的累计刻。
    不适配反向加商、未统一刻度或不同仪器。以整数或分数输入同一单位。
    """
    中点 = 核中点(配对, 日序)
    影 = {i:分(str(长)) for i,长 in 影.items()}
    if set(影) != set(日序) or any(v<=0 for v in 影.values()):
        raise ValueError('须逐日提供正影长')
    结果 = []
    for (a,b,c,d),中 in zip(配对,中点):
        实, 日差 = 影[a]-影[b], abs(影[c]-影[d])
        if not 0 < 实 < 日差:
            raise ValueError(f'超出减商且不足一日的试验范围 {a,b,c,d}')
        商 = 100*实/日差
        结果.append((实,日差,商,100*中 - 取商(商,法)/2))
    return 结果

def 合成影(日序, 中点, 商, 斜率=100, 截距=10000):
    """分段直线反例。商为刻，截距为顶点处影长。非太阳运动模型。"""
    商 = 分(str(商))
    if not 0 < 商 < 100 or 斜率 <= 0:
        raise ValueError('商须在0到100刻之间，斜率须为正')
    峰 = 中点 - 商/200
    影 = {i:截距-斜率*abs(t + 分(1,2) - 峰) for i,t in 日序.items()}
    if min(影.values()) <= 0:
        raise ValueError('请增大截距')
    return 影

def 报时(累计刻):
    日,刻 = divmod(分(累计刻), 100)
    段,余 = divmod(刻,分(25,6))
    return 日,'子丑寅卯辰巳午未申酉戌亥'[((段+1)//2)%12]+('初' if 段%2 else '正')+'〇一二三四'[int(余)]+'刻'
