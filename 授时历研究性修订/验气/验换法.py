"""独立核对换法结果。用逐式重算与区间开闭点复验，避免把人工偏移当成真错。"""
import unittest
from itertools import product
from collections import Counter
from 验气 import 分,读表,材料,推至,报时
from 换法 import (比法,比法候选,单笔,改影,式,四检,七日,二次影,试定位,原商,由商复影,日序,
                核中点,合成底影,日差,报刻界,换对)
from 换法排查 import 全检,两底,取交,取一式

处=材料.parent/'验算'


def 合(影,法):
    if not all(影[i]>0 for i in 影):
        return False
    for 侧 in (True,False):
        组=sorted((i for i in 影 if (日序[i]<69)==侧),key=日序.get)
        if any((影[j]-影[i])*(1 if 侧 else -1)<=0 for i,j in zip(组,组[1:])):
            return False
    try:
        return all(报时(x[3])==(68,'戌初二刻') for x in 推至(式.values(),日序,影,法))
    except ValueError:
        return False


class 换法验(unittest.TestCase):
    def test_方向(self):
        self.assertEqual(set(核中点(式.values(),日序)),{69})
        self.assertEqual(换对,((2,3),(4,5),(5,6),(6,7),(10,11),(12,13)))
        self.assertEqual(len(set(取一式())),32)
        组=Counter(tuple(比法候选(比法(单笔(i)))) for i in 日序)
        self.assertEqual(组[()],15)
        self.assertEqual(组[(83,86,87)],3)
        self.assertEqual(组[(89,90,91)],3)
        for i in 七日:
            self.assertEqual(组[(i,)],1)
        self.assertEqual(比法(日序),(2,0,2,0,0,0))

    def test_共同项和重复用笔(self):
        for 影 in 两底().values():
            变={i:分(3,2)*x+7 for i,x in 影.items()}
            for n,(a,b,_,_) in 式.items():
                self.assertEqual((变[a]-变[b])*日差(影,n),(影[a]-影[b])*日差(变,n))
            for i,j in 换对:
                for n in 日序:
                    s=改影(影,{n:分(1,2)})
                    # 从正推的原商之比倒求两个法的反比。
                    前,后=推至([式[i],式[j]],日序,s)
                    self.assertEqual(前[2]/后[2],日差(s,j)/日差(s,i))
        self.assertFalse(any(比法(单笔(88))))
        self.assertEqual(比法(单笔(77)),(-1,2,-1,0,0,0))

    def test_盲区与误指(self):
        基=合成底影()
        for 法 in 报刻界:
            移=改影(基,{i:2 for i in 日序 if 日序[i]>=69})
            self.assertEqual({报时(t)[1] for *_,t in 推至(式.values(),日序,移,法)},{'戌初三刻'})
            失,候,阶=全检(移,法)
            self.assertTrue(len(失)==16 and not 候 and 阶.包含(-2))
            误=改影(基,{86:-5,87:-5})
            失,候,_=全检(误,法)
            self.assertEqual((失,set(候)),((10,11),{88}))
            self.assertTrue(合(改影(误,{88:(候[88].左+候[88].右)/2}),法))
            self.assertEqual(set(全检(改影(基,{77:5}),法)[1]),{77})
            for i in 日序:
                for 值 in (分('-0.1'),分('0.1')):
                    self.assertTrue(合(改影(基,{i:值}),法))

    def test_区间开闭(self):
        self.assertIsNone(取交([(0,1,False),(0,-1,True)]))
        self.assertEqual(str(取交([(0,1,True),(0,-1,True)])),'[0,0]')
        self.assertIsNone(取交([(0,0,False)]))
        for 影,法,i in product(两底().values(),报刻界,(76,77,80,81,87,92,98)):
            s=改影(影,{i:5})
            失,候,_=全检(s,法)
            self.assertEqual(not 失,合(s,法))
            for j,界 in 候.items():
                for v,应合 in ((界.左,界.含左),(界.右,界.含右),((界.左+界.右)/2,True),
                           (界.左-分(1,10**6),False),(界.右+分(1,10**6),False)):
                    self.assertEqual(合(改影(s,{j:v}),法),应合)

    def test_二次影不能同刻(self):
        for 法,(a,b,_,_) in 报刻界.items():
            下=42*a/(41-a)
            上=40*b/(41+b)
            self.assertGreater(下,上)
            for t in [下,上,(下+上)/2]:
                影=二次影(-t/2)
                self.assertFalse(any(四检(影)))
                商=原商(影)
                self.assertEqual(商[5],41*t/(40-t))
                self.assertEqual(商[7],41*t/(42+t))
                self.assertTrue(商[5]>b or 商[7]<a)
        for 影 in 两底().values():
            商=原商(影)
            复=由商复影({i:商[i] for i in (2,3,5,7,8)})
            self.assertEqual(复,{i:(影[i]-影[81])/(影[78]-影[77]) for i in 七日})
            self.assertEqual(试定位(四检(影)),[])
            with self.assertRaises(ValueError):
                由商复影({**商,4:商[4]+分(1,1000)})

    def test_用独立插值核双偏(self):
        for 行 in 读表(处/'七日注偏.tsv'):
            峰,率,笔,量,*余=行
            误=dict(zip(map(int,笔.split('、')),map(分,量.split('、'))))
            s=改影(二次影(分(峰),分(率)),误)
            检=tuple(map(分,余[:4]))
            self.assertEqual(四检(s),检)
            self.assertEqual(试定位(检),[误])
            支=[i for i in 七日 if i not in 误][:3]
            for i in 七日:
                值=分(0)
                for j in 支:
                    项=s[j]
                    for k in 支:
                        if k!=j:
                            项*=分(日序[i]-日序[k],日序[j]-日序[k])
                    值+=项
                self.assertEqual(s[i]-值,误.get(i,0))

    def test_同刻界与撤式(self):
        for 名,基 in 两底().items():
            for 法 in 报刻界:
                self.assertTrue(合(基,法))
                行=[r for r in 读表(处/'撤换法.tsv') if r[:2]==[名,法]]
                self.assertEqual(len(行),33)
                self.assertLess(max(int(r[-1]) for r in 行[:-1]),int(行[-1][-1]))
                self.assertTrue(all(sum(map(int,r[-3:]))==56 for r in 行))
                if 名=='等日差':
                    self.assertEqual(max(int(r[-1]) for r in 行[:-1]),12)
                    self.assertEqual(int(行[-1][-1]),24)


if __name__=='__main__':
    unittest.main()
