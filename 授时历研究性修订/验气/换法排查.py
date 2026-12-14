"""己卯冬。从报刻反求一笔影长允许的改变量，不回写输入，不拟合日影曲线。"""
from dataclasses import dataclass
from itertools import product
from collections import Counter
from pathlib import Path
import argparse
from 换法 import (日序,式,法两端,间隔,合成底影,改影,报刻界,七日,四检,试定位,二次影)
from 验气 import 分,材料
from 试影 import 读影
from 复算 import 写表,要求


@dataclass(frozen=True)
class 区间:
    左: 分 | None = None
    右: 分 | None = None
    含左: bool = False
    含右: bool = False

    def 包含(self,x):
        return ((self.左 is None or x>self.左 or x==self.左 and self.含左) and
                (self.右 is None or x<self.右 or x==self.右 and self.含右))

    def __str__(self):
        return ('[' if self.含左 else '(')+('-∞' if self.左 is None else str(self.左))+','+(
            '∞' if self.右 is None else str(self.右))+(']' if self.含右 else ')')


def 取交(约束):
    """逐行给出常数、系数、可否等于零。解 常数+系数×改量 ≥ 0 或 > 0。"""
    左=右=None
    含左=含右=False
    for 常,系,闭 in 约束:
        if not 系:
            if 常<0 or 常==0 and not 闭:
                return None
            continue
        端=分(-常,系)
        if 系>0:
            if 左 is None or 端>左:
                左,含左=端,闭
            elif 左==端:
                含左=含左 and 闭
        elif 右 is None or 端<右:
            右,含右=端,闭
        elif 右==端:
            含右=含右 and 闭
    if 左 is not None and 右 is not None and (左>右 or 左==右 and not (含左 and 含右)):
        return None
    return 区间(左,右,含左,含右)


def 逐约束(影,法,选择):
    """正影、同侧严格单调以及所选各式同报目标刻。下式以加到当前影长上的量为正。"""
    for i,v in 影.items():
        yield 0,v,{i:1},False
    for 侧 in (True,False):
        号=sorted((i for i in 日序 if (日序[i]<69)==侧),key=日序.get,reverse=侧)
        for i,j in zip(号,号[1:]):
            yield 0,影[i]-影[j],{i:1,j:-1},False
    左,右,含左,含右=报刻界[法]
    for n in 选择:
        a,b,_,_=式[n]
        c,d=法两端(n)
        实,率=影[a]-影[b],影[c]-影[d]
        for 端,向,闭 in ((左,1,含左),(右,-1,含右)):
            系={i:向*((i==a)-(i==b)-端*((i==c)-(i==d))) for i in {a,b,c,d}}
            yield n,向*(实-端*率),系,闭


def 全检(影,法,选择=None):
    要求(影.keys()==日序.keys(),'须提供本组28笔，每笔一次')
    return 检约束(list(逐约束(影,法,式 if 选择 is None else 选择)))


def 检约束(约束):
    失=[(n,系) for n,常,系,闭 in 约束 if 常<0 or 常==0 and not 闭]
    if not 失:
        return (),{},None
    # 一笔改动必须触及每一个失合的条件。直接取位置交集即可安全缩小搜索。
    可疑=set.intersection(*(set(系) for _,系 in 失))
    候={}
    for i in sorted(可疑):
        界=取交((常,系.get(i,0),闭) for _,常,系,闭 in 约束)
        if 界 is not None:
            候[i]=界
    # 冬后整体平移与单笔改动是两个独立假设。含物理约束，不能只看商。
    阶=取交((常,sum(v for i,v in 系.items() if 日序[i]>=69),闭) for _,常,系,闭 in 约束)
    return tuple(sorted({n for n,_ in 失})),候,阶


def 判(失,候):
    return '全合' if not 失 else '单笔无解' if not 候 else '单笔唯一' if len(候)==1 else '多笔可选'


def 列候(候):
    return ' '.join(f'{i}{界}' for i,界 in 候.items()) or '—'


def 核输入(路径):
    信息,序,影=读影(路径)
    要求(序==日序,'限己卯冬28个原编号及九月朔起日序，不能挪用其他年份')
    print(*信息,sep=' / ')
    for 法 in 报刻界:
        失,候,阶=全检(影,法)
        print(法,判(失,候),'失合式',失,'单笔可加量',列候(候),'冬后整体可加量',阶 or '—')
    print('0指正值或同侧方向条件。全合只说明无需改量。各假设分开列示，不改原表。')


def 曲线反查(处):
    反例=[]
    for 法 in 报刻界:
        for 名,误 in [('冬后全加二',{i:2 for i in 日序 if 日序[i]>=69}),('两笔同减五',{86:-5,87:-5})]:
            失,候,阶=全检(改影(合成底影(),误),法)
            if 名=='冬后全加二':
                要求(len(失)==16 and not 候 and 阶.包含(-2),'未认出冬后整体偏移')
            else:
                要求(set(候)=={88},'两笔反例未指向第三笔')
            反例.append((名,法,'、'.join(map(str,失)),列候(候),阶 or '—'))
    写表(处/'换法误指.tsv','偏读 商法 失合式 单笔可加量 冬后整体可加量',反例)
    表=[]
    for 法,(a,b,含下,含上) in 报刻界.items():
        # 仿射变换后二次影可写为 常数−系数×(距中点日数+t/2)²。
        需下=(间隔+1)*a/(间隔-a)
        需上=(间隔-1)*b/(间隔+b)
        要求(需下>需上,'二次曲线在此界内不能排除')
        表.append((法,a,b,b/a,需下,需上,需下-需上))
    写表(处/'换法验曲.tsv','商法 日商下界 日商上界 同实法比严格上界 第七要求下界 第五要求上界 界差',表)
    # 完全光滑的非二次扰动，同样会让校验失合。不给它指定错笔。
    for 次 in (3,4):
        影=改影(二次影(),{i:(日序[i]-分(137,2))**次/10**5 for i in 七日})
        检=四检(影)
        要求(any(检) and not 试定位(检),'光滑反例需重核')


def 两底():
    # 第一组每个一日差均为100。第二组叠加二次项，令日差随日期改变。
    基=合成底影()
    变=改影(基,{i:分('0.183')**2-(日序[i]-分(137,2)+分(183,1000))**2 for i in 日序})
    return {'等日差':基,'变日差':变}


def 取一式():
    组={}
    for n,(a,b,_,_) in 式.items():
        组.setdefault((a,b),[]).append(n)
    return list(product(*组.values()))


def 试查(处):
    总表,逐查=[],[]
    for 名,基 in 两底().items():
        for 法 in 报刻界:
            要求(not 全检(基,法)[0],'合成底影须全合')
            for 量 in (分(1,10),1,2,5,10):
                计=Counter()
                for i,向 in product(sorted(日序),(-1,1)):
                    偏=量*向
                    影=改影(基,{i:偏})
                    失,候,阶=全检(影,法)
                    if 失:
                        要求(i in 候 and 候[i].包含(-偏),'真注入位置或改量被排除')
                    类=判(失,候)
                    计[类]+=1
                    逐查.append((名,法,i,偏,类,'、'.join(map(str,失)) or '—',列候(候),阶 or '—'))
                总表.append((名,法,量,计['全合'],计['多笔可选'],计['单笔唯一'],计['单笔无解']))
    写表(处/'换法盲查.tsv','底影 商法 笔 注入量 判别 失合式 单笔可加量 冬后整体可加量',逐查)
    写表(处/'换法盲查汇总.tsv','底影 商法 偏量绝对值 全合 多笔可选 单笔唯一 单笔无解',总表)
    print('两组底影，三种商法，单笔正负五档，共',len(逐查),'次。失合时真笔与反向改量均在候选内。')


def 撤换法(处):
    """每个晷差只保留一个法，一共32种，不先挑表现差的一种作对照。"""
    组=取一式()
    要求(len(组)==32 and all(len(子)==10 for 子 in 组),'同实取一式数目有变')
    行=[]
    for 名,基 in 两底().items():
        for 法 in 报刻界:
            例=[]
            for i,偏 in product(sorted(日序),(-5,5)):
                s=改影(基,{i:偏})
                例.append((i,偏,list(逐约束(s,法,式))))
            得=[]
            for 子 in 组+[tuple(式)]:
                计=Counter()
                for i,偏,约 in 例:
                    失,候,_=检约束([x for x in 约 if not x[0] or x[0] in 子])
                    if 失:
                        要求(i in 候 and 候[i].包含(-偏),'撤式后丢真值')
                    计[判(失,候)]+=1
                得.append(计['单笔唯一'])
                行.append((名,法,'、'.join(map(str,子)),计['全合'],计['多笔可选'],计['单笔唯一']))
            print(名,法,'正负5单位，56次中唯一定位，十式',min(得[:-1]),'至',max(得[:-1]),'十六式',得[-1])
    写表(处/'撤换法.tsv','底影 商法 保留式 全合 多笔可选 单笔唯一',行)


def 出表(处):
    处.mkdir(parents=True,exist_ok=True)
    曲线反查(处)
    试查(处)
    撤换法(处)


if __name__=='__main__':
    解析=argparse.ArgumentParser(description=__doc__)
    解析.add_argument('输入',type=Path,nargs='?',help='同台同器影表，格式见材料/合成示例.tsv')
    参数=解析.parse_args()
    if 参数.输入 is None:
        出表(材料.parent/'验算')
    else:
        try:
            核输入(参数.输入)
        except (ValueError,OSError,ZeroDivisionError) as 错:
            解析.error(str(错))
