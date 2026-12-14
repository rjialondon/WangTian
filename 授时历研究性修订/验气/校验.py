"""以独立的有理数方程消元、原文日期和合成影正推核验模型。"""
import re
import sys
import unittest
from itertools import combinations,product
from math import comb
from 验气 import (材料, Path, 读表, 报时, 分, 配日, 推至, 合成影, 由测日重建, 读测日, 干支, 核中点, 还日, 历序)
from 复算 import 先推

def 等式(配对, 记录):
    号列=sorted({i for e in 配对 for i in e})
    n=len(号列)+1
    表=[]
    for a,b,c,d in 配对:
        表.append([分(i in (a,b)) for i in 号列]+[分(-1),分(0)])
        表.append([分((i==d)-(i==c)) for i in 号列]+[分(0),分(1)])
    for k,t in 记录.items():
        表.append([分(i==k) for i in 号列]+[分(0),分(t)])
    秩=0
    for j in range(n):
        for k in range(秩,len(表)):
            if 表[k][j]:
                表[k],表[秩]=表[秩],表[k]
                行=[v/表[秩][j] for v in 表[秩]]
                for l,余 in enumerate(表):
                    if l!=秩 and 余[j]:
                        表[l]=[x-余[j]*y for x,y in zip(余,行)]
                表[秩]=行
                秩+=1
                break
    if any(r[-1] for r in 表[秩:]):
        raise ValueError('等式不相容')
    return 秩, {i:表[k][-1] for k,i in enumerate(号列)} if 秩==n else None

def 核书(文件):
    文=Path(文件).read_text(encoding='utf-8').splitlines()
    段=''.join(文[22245:22301])
    遮,次数=re.subn('景(?:[一二三四五六七八九十]+[丈尺寸分釐毫])+','景□',段)
    遮=re.sub('餘[^以]*進二位以己巳庚午景相減餘.*?冬至此取',
           '〔晷差数遮〕進二位以己巳庚午景相減〔法数、商及中间计算遮〕得〔所报日刻遮〕冬至此取',遮)
    if 次数!=29 or 遮!=''.join((材料/'遮数摘录.txt').read_text().splitlines()):
        raise ValueError('原文节录有变')
    for 号,月,日,名,始,终 in 读表(材料/'测日.tsv'):
        if 名 not in ''.join(文[int(始)-1:int(终)]).replace('夘','卯'):
            raise ValueError('测日定位失败 '+号)
    print('卷五十二第22246至22301行，29处引数已遮，28个测日行号核合。')

class 测试(unittest.TestCase):
    def setUp(self):
        self.P,self.锚,self.长,self.朔,self.D,self.M,self.复=先推()

    def test_先推后比(self):
        self.assertEqual(self.复,读测日(材料/'测日.tsv'))
        self.assertEqual(self.长,(30,30,29,29))
        # 另从完整测日正向求中点，避免用复原值证明原书等和。
        d=list(历序(读测日(材料/'测日.tsv')))[0][2]
        self.assertEqual(核中点(self.P,d),[分(69)]*16)
        self.assertEqual(还日(68,self.长,self.朔),(11,9,'癸丑'))
        self.assertEqual(报时(6882),(68,'戌初二刻'))
        self.assertEqual(报时(6870),(68,'申正三刻'))

    def test_原文日名(self):
        文=(材料/'遮数摘录.txt').read_text().replace('夘','卯')
        self.assertNotIn('癸丑',文)
        self.assertNotIn('戌初二刻',文)
        self.assertNotRegex(文,'[丈尺寸分釐毫]')
        字='〇一二三四五六七八九'
        def 数(n):
            return ('' if n<10 else ('二' if n>=20 else '')+'十')+(字[n%10] if n%10 else '')
        上次=0
        for i in range(73,102):
            月,日,名=self.复[98 if i==100 else i]
            日名='朔' if 日==1 else ('初' if 日<10 else '')+数(日)+'日'
            原=(('正' if 月==13 else 数(月))+'月' if 月!=上次 else '')
            原+=名+'朔景□' if 日==1 else 日名+名+'景□'
            self.assertIn(原,文)
            上次=月
        self.assertEqual(文.count('景□'),29)

    def test_独立消元(self):
        self.assertEqual(等式(self.P,{})[0],22)
        self.assertEqual(等式(self.P,{k:self.D[k] for k in self.锚}),(29,self.D))
        for 撤 in self.锚:
            六={k:self.D[k] for k in self.锚 if k!=撤}
            self.assertEqual(等式(self.P,六)[0],28)
            with self.assertRaises(ValueError):配日(self.P).复原(六)

    def test_七日计数(self):
        # 其余每组任选一天，指定的一组必须两侧各取一天。
        组=配日(self.P).组
        总数=0
        for i,(正,反) in enumerate(组):
            n=len(正)*len(反)
            for j,(p,q) in enumerate(组):
                if i!=j:n*=len(p+q)
            总数+=n
        self.assertEqual(总数,49122)
        self.assertEqual(len(set(配日(self.P).最小选法())),总数)

    def test_覆盖后半日(self):
        # 每隔0.1刻取一次原商。改回原文的相距折半，再独立核通式。
        for t in range(1,1000):
            q=分(t,10)
            影=合成影(self.D,self.M,q)
            结果=推至(self.P,self.D,影)
            for (a,b,c,d),(实,法,商,积) in zip(self.P,结果):
                先日=self.D[a]
                对刻=100*先日+50+(100*(self.D[b]-先日)-100*实/法)/2
                self.assertEqual(商,q)
                self.assertEqual(积,对刻)
                self.assertEqual(积,6900-q/2)

    def test_商余与等比(self):
        影=合成影(self.D,self.M,'36.5')
        for 法,落 in [('留余','6881.75'),('截商','6882'),('近商','6881.5')]:
            取=lambda y:[e[-1] for e in 推至(self.P,self.D,y,法)]
            self.assertEqual(取(影),[分(落)]*16)
            self.assertEqual(取(影),取({k:8*v+12 for k,v in 影.items()}))

    def test_冲突不吞(self):
        with self.assertRaises(ValueError):推至(self.P,self.D,{i:1 for i in self.D})
        with self.assertRaises(ValueError):核中点(self.P,{**self.D,75:1})
        with self.assertRaises(ValueError):配日(self.P+[(73,74,75,74)])
        with self.assertRaises(ValueError):由测日重建({74:self.锚[74]},self.P)
        with self.assertRaises(ValueError):配日(self.P).复原({**self.D,74:self.D[74]+1})

    def test_同台同器(self):
        import tempfile
        from 试影 import 调用
        影=材料/'合成示例.tsv'
        信息,表=调用(影,材料/'配对.tsv','留余')
        self.assertEqual(信息[-1],'合成')
        self.assertEqual(len(表),16)
        self.assertTrue(all(s[2]==分(457,10) for s in 表))
        with tempfile.TemporaryDirectory() as 目录:
            临=Path(目录)/'样本.tsv'
            for 字 in ('模拟表','模拟台','合成','任意单位'):
                临.write_text(影.read_text().replace(字,'另分一组',1))
                with self.assertRaises(ValueError):调用(临,材料/'配对.tsv','留余')
            临.write_text('号 日序 影长 台 器 单位 来源\n'.replace(' ','\t')+
                   '1\t7\t130\t甲\t乙\t格\t合成\n2\t12\t123\t甲\t乙\t格\t合成\n3\t13\t103\t甲\t乙\t格\t合成\n')
            法=Path(目录)/'取.tsv'
            法.write_text('式\t实早\t实晚\t法早\t法晚\n1\t1\t2\t2\t3\n')
            self.assertEqual(调用(临,法,'留余')[1][0][-1],分(1965,2))

if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--元史':
        核书(sys.argv[2]);del sys.argv[1:]
    unittest.main()
