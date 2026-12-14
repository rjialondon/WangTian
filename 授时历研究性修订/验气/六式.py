"""己卯冬取对检验。先只用日期，封存候选后才与原式比较。"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path

from 选日 import 遮式选日, 按日配对, 首选, 逐式
from 验气 import 分, 材料, 读配对, 报时, 推至
from 复算 import 写表, 要求

# 以下六项只在比较阶段命名。顺序按原书求实的先后。
六项 = {
    '甲':(78,80,80,81),
    '乙':(76,82,81,82),
    '丙':(76,82,82,84),
    '丁':(83,85,87,83),
    '戊':(83,85,85,88),
    '己':(87,88,85,88),
}
商法 = ('留余','截商','近商')


def 遮日(序,原和):
    for n in (1,2):
        for 缺 in combinations(sorted(序),n):
            组 = 按日配对({i:t for i,t in 序.items() if i not in 缺})
            取 = 首选(组)
            情形 = '落后' if 原和 not in 取 else ('并列' if len(取)>1 else '独居首位')
            yield n,','.join(map(str,缺)),','.join(map(str,取)),情形


def 日期阶段(处):
    序,组,全部 = 遮式选日()
    首 = 首选(组)
    要求(len(首)==1,'取对数并列，不强选')
    和 = 首[0]
    候 = 全部[和]
    计数 = [(k,分(k+1,2),len(组[k]),len(全部[k])) for k in 组]
    写表(处/'各中点.tsv','两端日序和 正午中点 取对数 邻日式数',计数)
    写表(处/'未对书候选.tsv','实早 实晚 法早 法晚',候)
    撤 = list(遮日(序,和))
    写表(处/'撤日查中心.tsv','撤去笔数 所撤引号 首位日序和 原中心',撤)
    print('日期取对',计数[:3])
    for n in (1,2):
        print(f'撤{n}笔',dict(Counter(r[3] for r in 撤 if r[0]==n)))
    return 序,和,候


def 对书(候,原):
    要求(len(候)==len(set(候))==22 and len(set(原))==len(原)==16,'取法数有变')
    要求(set(原)<=set(候),'漏掉原式')
    要求({e[:2] for e in 候}=={e[:2] for e in 原},'求实取对不同')
    要求(set(候)-set(原)==set(六项.values()),'新增取法有变')
    名 = {e:f'原{i}' for i,e in enumerate(原,1)}
    名.update({e:'候'+k for k,e in 六项.items()})
    return 名


def 合成(甲合,丙合,层):
    """全为构造的任意单位。固定三种商法共用同一组证例。
    选 0.3749 使一项商仍在三法交集，而换除数后超过三个上界。
    """
    m = 分(9,25)
    紧 = 分(3749,10000)
    t = m if 甲合 else 紧
    z = [分(46,100),分(385,1000),紧,m][层]
    s = {73:91+m,74:91,75:90,83:70,87:69,86:68,88:69-m,
         89:49,90:50,91:51,92:50-m,93:39+m,94:40,95:39,
         96:31+m,97:31,98:30,99:29+m,101:29}
    s[85] = s[83]-z
    s[84] = s[85]+z/m
    s[82] = s[84]+(1 if 丙合 else 2)
    s[81] = s[82]+1
    s[80] = s[81]+1+m-t
    s[79] = s[80]+1
    s[76] = s[82]+m
    s[77] = s[76]+1
    s[78] = s[77]+1
    return {k:分(v) for k,v in s.items()}


def 允许模式():
    # 六位依次为甲乙丙丁戊己。必要性证明见选日说明。
    return {''.join(map(str,(a,b,c,d,e,f))) for a,b,c,d,e,f in product((0,1),repeat=6)
            if b and e<=d<=f}


def 合成检验(处,序,和,候,名):
    影表,复算表,模式表 = [],[],[]
    中点 = 分(和+1,2)
    目标 = (int(中点)-1,'戌初二刻')
    案号 = 0
    for a,c,层 in product((False,True),(False,True),range(4)):
        案号 += 1
        影 = 合成(a,c,层)
        要求(影.keys()==序.keys() and min(影.values())>0,'合成表不全')
        for i,j in combinations(序,2):
            if (2*序[i]-和)*(2*序[j]-和)>0:
                要求((影[i]-影[j])*(abs(2*序[j]-和)-abs(2*序[i]-和))>0,'同侧不单调')
        影表.append((案号,*(影[i] for i in sorted(影))))
        三法 = []
        for 法 in 商法:
            逐行 = 推至(候,序,影,法)
            标 = {}
            for e,行 in zip(候,逐行):
                实,差,原商,积,疑 = 逐式(e,序,影,法)
                要求(not 疑 and 行==(实,差,原商,积),'两次正推不符')
                日,时 = 报时(积)
                标[e] = int((日,时)==目标)
                if 名[e].startswith('原'):
                    要求(标[e]==1,'原书列式未全合')
                复算表.append((案号,法,名[e],实,差,原商,日,积-100*日,时,标[e]))
            三法.append(''.join(str(标[e]) for e in 六项.values()))
        要求(len(set(三法))==1,'三商法分歧')
        模式表.append((案号,*三法,三法[0].count('1')))
    for i in range(1,4):
        要求({r[i] for r in 模式表}==允许模式(),'可行模式未尽')
    写表(处/'六式合成影.tsv','案 '+' '.join(map(str,sorted(序))),影表)
    写表(处/'六式逐算.tsv','案 商法 式 实 法 原商刻 日序 日内刻 报刻 同刻',复算表)
    写表(处/'六式同刻.tsv','案 留余甲乙丙丁戊己 截商甲乙丙丁戊己 近商甲乙丙丁戊己 候选同刻数',模式表)
    print(f'原书16式全合。有且仅有{len(模式表)}种同刻组合，{len(复算表)}次正推核同。')


def 全验(处):
    处.mkdir(exist_ok=True,parents=True)
    序,和,候 = 日期阶段(处)
    名 = 对书(候,读配对())
    写表(处/'选日对书.tsv','式 实早 实晚 法早 法晚',[(名[e],*e) for e in 候])
    合成检验(处,序,和,候,名)


if __name__=='__main__':
    全验(材料.parent/'验算')
