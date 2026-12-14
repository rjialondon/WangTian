"""独立检查日期枚举、证明等式、合成例覆盖与边界。"""
import unittest
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from 验气 import 读表, 读配对, 材料, 核中点
from 选日 import 按日配对, 首选, 遮式选日, 邻日取法, 自选试影, 逐式
from 六式 import 六项, 全验

class 查选日(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.临 = TemporaryDirectory()
        cls.addClassCleanup(cls.临.cleanup)
        cls.地 = Path(cls.临.name)
        全验(cls.地)
        cls.序,cls.组,cls.候 = 遮式选日()

    def test_不读原式(self):
        打开 = Path.open
        def 限读(p,*a,**k):
            self.assertEqual(p,材料/'测日.tsv')
            return 打开(p,*a,**k)
        with patch.object(Path,'open',限读):
            序,组,候 = 遮式选日()
        self.assertEqual(首选(组),[137])
        self.assertEqual(sum(map(len,组.values())),378)
        self.assertEqual(sorted((len(v) for v in 组.values()),reverse=True)[:3],[10,9,7])
        self.assertEqual(len(候[136]),22)
        self.assertEqual(len(候[137]),22)
        self.assertEqual(set(组[137]),{e[:2] for e in 读配对()})
        self.assertEqual(set(候[137]),set(读配对())|set(六项.values()))

    def test_换号与换历元(self):
        # 号、顺序和绝对日序都不应帮忙选出中心。
        转 = lambda i: 301-i
        改 = {转(i):v-200 for i,v in reversed(list(self.序.items()))}
        组 = 按日配对(改)
        self.assertEqual(首选(组),[-263])
        候 = 邻日取法(改,组[-263])
        self.assertEqual(候,[tuple(map(转,e)) for e in self.候[137]])
        self.assertEqual(len(首选(按日配对({1:0,2:2,3:5}))),3)
        with self.assertRaises(ValueError):按日配对({1:2,2:2})

    def test_全中点独立搜索(self):
        # 固定任意连续日轴，逐点反射到对侧，与两两枚举对照。
        序=self.序
        所在={v:k for k,v in 序.items()}
        for k in range(min(序.values())*2,max(序.values())*2+1):
            对={(i,所在[k-x]) for i,x in 序.items() if 2*x<k and k-x in 所在}
            法={(a,b,c,d) for a,b in 对 for c,d in combinations(sorted(序,key=序.get),2)
                if 序[d]-序[c]==1 and len({a,b,c,d})==3
                and (2*序[c]-k)*(2*序[d]-k)>0}
            self.assertEqual(对,set(self.组.get(k,[])))
            self.assertEqual(法,set(self.候.get(k,[])))

    def test_撤日(self):
        撤=读表(self.地/'撤日查中心.tsv')
        self.assertEqual(Counter((n,r) for n,缺,k,r in 撤),
             {('1','独居首位'):20,('1','并列'):8,('2','独居首位'):239,('2','并列'):113,('2','落后'):26})

    def test_合成逐行(self):
        # 从导出影按起日正午加相距折半复核，用精确区间判断是否同刻。
        顶 = (self.地/'六式合成影.tsv').read_text().splitlines()[0].split()[1:]
        例 = {int(n):dict(zip(map(int,顶),map(F,v))) for n,*v in 读表(self.地/'六式合成影.tsv')}
        式 = {n:tuple(map(int,e)) for n,*e in 读表(self.地/'选日对书.tsv')}
        实见 = {商法:set() for 商法 in ('留余','截商','近商')}
        for 商法,模式 in 实见.items():
            for s in 例.values():
                命中=set()
                for 名,(a,b,c,d) in 式.items():
                    除 = 100*(s[a]-s[b])/abs(s[c]-s[d])
                    q = {'留余':除,'截商':除//1,'近商':(除+F(1,2))//1}[商法]
                    刻 = 100*self.序[a]+50+F(100*(self.序[b]-self.序[a])-q,2)-6800
                    if F(487,6)<=刻<F(493,6):命中.add(名)
                self.assertTrue(all(f'原{i}' in 命中 for i in range(1,17)))
                模式.add(tuple(('候'+字 in 命中) for 字 in '甲乙丙丁戊己'))
        self.assertEqual(len(例),16)
        for 模式 in 实见.values():
            self.assertEqual(len(模式),16)
            self.assertTrue(all(b and (not e or d) and (not d or f) for a,b,c,d,e,f in 模式))
        self.assertEqual(len(读表(self.地/'六式逐算.tsv')),1056)

    def test_夹商恒等式(self):
        # 用不等的商来检验。合成证例中的第7、8式恰好等商，不能单靠它们验证一般结论。
        网=[F(x,1000) for x in range(355,381)]
        for p,v in product(网,repeat=2):
            x,w=1+v,1+p
            s={82:0,81:w,77:w+v*w,76:w+v*w-x}
            self.assertEqual(s[76]/x,p)
            q=s[76]/w
            self.assertEqual(q,(p+p*v)/(1+p))
            self.assertTrue(min(p,v)<=q<=max(p,v))
            y,z=p,v
            u=z/(1+y-z)
            self.assertEqual(z,(u+u*y)/(1+u))
            h=y/(1+y-z)
            self.assertTrue(min(y,z)<=h<=max(y,z))

    def test_试影查疑(self):
        序={1:2,2:8,3:9}
        for s in ({1:2,2:5,3:4},{1:7,2:5,3:5},{1:7,2:5,3:6}):
            self.assertTrue(逐式((1,2,2,3),序,s,'留余')[-1])
        列=list(自选试影(材料/'合成示例.tsv','留余'))
        self.assertEqual(len(列),1)
        self.assertEqual(len(列[0][3]),22)
        self.assertTrue(all(r[2]==F(457,10) and not r[4] for e,r in 列[0][3]))
        错=self.地/'两器.tsv'
        错.write_text((材料/'合成示例.tsv').read_text().replace('模拟表','另表',1))
        with self.assertRaises(ValueError):list(自选试影(错,'留余'))

if __name__=='__main__':unittest.main()
