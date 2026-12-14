"""独立复核省式。在验气目录运行 python3 -B 验省式.py。"""
from collections import Counter
from fractions import Fraction as 分
from itertools import combinations, permutations
import unittest

from 验气 import 读表, 材料
from 省式 import 四商, 补两商, 补全原商, 最小排法

处 = 材料.parent/'验算'
序 = {int(n):int(t) for n,_,t,_ in 读表(处/'先推日期.tsv')}
原 = {n:tuple(map(int,r[:4])) for n,*r in 读表(材料/'配对.tsv')}
全 = {**原, **{n[1:]:tuple(map(int,r)) for n,*r in 读表(处/'选日对书.tsv') if n.startswith('候')}}
同侧 = {(i,j) for i,j in permutations(序,2)
      if 序[j]<序[i]<69 or 69<=序[i]<序[j]}
影例 = {(int(k),n):dict(zip(sorted(序),map(分,r))) for k,n,*r in 读表(处/'单式偏刻影.tsv')}


def 直商(影,式):
    a,b,c,d=式
    return (影[a]-影[b])/abs(影[c]-影[d])


def 全排(用商):
    """每一位代表一种子集，65536张图同时求传递闭包，不借助下界剪枝。"""
    满=(1<<65536)-1
    标={str(i+1):(满//((1<<(1<<i))+1))<<(1<<i) for i in range(16)}
    路={(i,j):满 if (i,j) in 同侧 else 0 for i in 序 for j in 序}
    for n,(a,b,c,d) in 原.items():
        # 三笔上，晷差为正而短于日差。实的两端不能分居最长与最短。
        三笔=set((a,b,c,d))
        可行=[排 for 排 in permutations(三笔) if 排.index(b)-排.index(a)==1
             and all(排.index(x)<排.index(y) for x,y in 同侧 if x in 三笔 and y in 三笔)]
        for i,j in permutations(三笔,2):
            if 可行 and all(排.index(i)<排.index(j) for 排 in 可行):
                路[i,j]|=标[n]
    if 用商:
        路[81,76]|=标['7']&标['8']
        路[76,82]|=标['4']&标['7']
    for k in 序:
        for i in 序:
            if 路[i,k]:
                for j in 序:
                    路[i,j]|=路[i,k]&路[k,j]
    assert sum(bool(v) for v in 路.values())==375
    成=满
    for 位 in 路.values():
        if 位:
            成&=位
    while 成:
        一位=成&-成
        子=一位.bit_length()-1
        yield frozenset(n for n in 标 if 子 & (1<<(int(n)-1)))
        成^=一位


def 模秩(式):
    """固定9/25，清分母再模素数。模秩给有理数秩的下界。"""
    行列=[]
    for a,b,c,d in 式:
        长,短=sorted((c,d),key=lambda i:abs(2*序[i]-137))
        行列.append([25*((n==a)-(n==b))-9*((n==长)-(n==短)) for n in 序])
    秩=0
    for j in range(len(序)):
        枢=next((i for i in range(秩,len(行列)) if 行列[i][j]%1009),None)
        if 枢 is None:
            continue
        行列[秩],行列[枢]=行列[枢],行列[秩]
        for i in range(秩+1,len(行列)):
            倍=行列[i][j]*pow(行列[秩][j],-1,1009)
            行列[i]=[(v-倍*w)%1009 for v,w in zip(行列[i],行列[秩])]
        秩+=1
    return 秩


class 核省式(unittest.TestCase):
    def test_遍历(self):
        self.assertEqual(len(同侧),183)
        self.assertGreater(1+1/分('0.38')-1/分('0.355'),0)
        for 用商 in (False,True):
            全部=list(全排(用商))
            方案,统计,_=最小排法(用商)
            计=Counter(map(len,全部))
            self.assertEqual([计[n] for n in range(17)],[数 for _,数 in 统计])
            self.assertEqual(set(map(frozenset,方案)),{s for s in 全部 if len(s)==min(计)})

    def test_反转(self):
        证=读表(处/'反转影序.tsv')
        self.assertEqual(len(证),12)
        基=影例[16,'对照']
        for 撤,i,j,*列 in 证:
            影=dict(zip(sorted(序),map(分,列)))
            self.assertTrue(all(影[a]>影[b] for a,b in 同侧))
            self.assertGreater(基[int(i)],基[int(j)])
            self.assertLess(影[int(i)],影[int(j)])
            for n,e in 原.items():
                if n not in 撤.split('、'):
                    self.assertEqual(直商(影,e),分(9,25))

    def test_影差界(self):
        界=读表(处/'丁丑己丑影差界.tsv')
        self.assertEqual([行[5:] for 行 in 界],[['187/413','193/407','1','0'],
                       ['31/69','8/17','0','1'],['5/11','129/271','0','1']])
        for (数,_),影 in 影例.items():
            if 数==22:
                x,y=(直商(影,全[n]) for n in ('11','戊'))
                self.assertEqual((影[85]-影[87])/(影[83]-影[88]),(1-x*y)/((1+x)*(1+y)))

    def test_未定(self):
        见=set()
        for k,a,b,c,*列 in 读表(处/'影序未定.tsv'):
            影=dict(zip(sorted(序),map(分,列)))
            self.assertTrue(all(影[i]>影[j] for i,j in 同侧))
            self.assertTrue(all(直商(影,e)==分(9,25) for e in (原 if k=='16' else 全).values()))
            for i,j,字 in [(85,87,a),(89,94,b),(95,96,c)]:
                self.assertEqual(字,'等' if 影[i]==影[j] else '长' if 影[i]>影[j] else '短')
            if k=='22':
                self.assertEqual(a,'长')
            见.add((k,a,b,c))
        self.assertEqual(Counter(t[0] for t in 见),{'16':27,'22':9})

    def test_逐行(self):
        算={}
        for (数,目标),影 in 影例.items():
            基=影例[数,'对照']
            self.assertEqual(sum((影[i]-影[j])*(基[i]-基[j])>0 for i,j in combinations(序,2)),378)
            for n,(a,b,c,d) in (原 if 数==16 else 全).items():
                实,法=影[a]-影[b],abs(影[c]-影[d])
                商=100*实/法
                for 名,取 in [('留余',商),('截商',int(商)),('近商',int(商+分(1,2)))]:
                    刻=100-分(取,2)
                    self.assertTrue(分(481,6)<=刻<分(493,6))
                    报='戌初二刻' if 刻>=分(487,6) else '戌初一刻'
                    self.assertEqual(n==目标,报=='戌初一刻')
                    算[str(数),目标,名,n]=list(map(str,(实,法,商,刻,报)))
        表=读表(处/'单式偏刻核.tsv')
        self.assertEqual(len(表),1842)
        self.assertEqual(算,{tuple(r[:4]):r[4:] for r in 表})

    def test_截商遮掉了差(self):
        for n,e in 原.items():
            self.assertEqual(int(100*直商(影例[16,'8'],e)),38 if n=='8' else 36)
        self.assertEqual(100*直商(影例[16,'8'],原['4']),分(621,17))

    def test_两商补全(self):
        for 组 in 四商:
            for (数,_),影 in 影例.items():
                if 数!=22:
                    continue
                商={n:直商(影,全[n]) for n in 组}
                for i,j in combinations(组,2):
                    self.assertEqual(补两商(组,{i:商[i],j:商[j]}),商)

    def test_分开原式与候选(self):
        # 第2、5式为0.9、0.1。此时第6式为0.5，候选甲却为4.5日。
        商={n:分(9,25) for n in 全}
        商.update({'2':分(9,10),'5':分(1,10)})
        del 商['6'],商['甲']
        原组={n:q for n,q in 商.items() if n in 原}
        self.assertEqual(补全原商(原组)['6'],分(1,2))
        with self.assertRaises(ValueError):
            补全原商(商,True)
        for 错 in [dict(原组,**{'6':分(1,3)}),{n:q for n,q in 原组.items() if n!='1'}]:
            with self.assertRaises(ValueError):
                补全原商(错)

    def test_完整商下界(self):
        见=set()
        样={k:[] for k in ('16','22')}
        for (k,_),影 in 影例.items():
            样[str(k)].append({n:直商(影,e) for n,e in (原 if k==16 else 全).items()})
        for 数,_,最少,列 in 读表(处/'完整商最少式.tsv'):
            选=frozenset(列.split('、'))
            self.assertEqual(len(选),int(最少))
            self.assertEqual(模秩(全[n] for n in 选),len(选))
            for 商 in 样[数]:
                self.assertEqual(补全原商({n:商[n] for n in 选},数=='22'),商)
            见.add((数,选))
        for 式,数,应有 in [(原,14,9),(全,16,216)]:
            self.assertEqual(模秩(式.values()),数)
            self.assertEqual(sum(k==str(len(式)) for k,_ in 见),应有)


if __name__=='__main__':
    unittest.main()
