"""离线复算、逐日遮去、替换一日、合成影试推。所有导出均可重建。"""
from collections import Counter
from itertools import combinations
import argparse
from 验气 import (分, 读表, 读配对, 读测日, 日期字, 还日, 由测日重建, 历序, 配日, 核中点,
                  合成影, 报时, 推至, 材料, Path, csv)

def 要求(真,话):
    if not 真:
        raise ValueError(话)

def 写表(位置,栏,行):
    with 位置.open('w',encoding='utf-8',newline='') as 流:
        记=csv.writer(流,delimiter='\t',lineterminator='\n')
        记.writerow(栏.split())
        记.writerows(行)

def 先推():
    配对=读配对()
    记录=读测日(材料/'仅七日.tsv')
    长,朔,日序,中点=由测日重建(记录,配对)
    预测={i:还日(t,长,朔) for i,t in 日序.items()}
    return 配对,记录,长,朔,日序,中点,预测

def 合成正推(配对,日序,中点,商):
    影=合成影(日序,中点,商)
    结果=[]
    for 法 in ('留余','截商','近商'):
        表=推至(配对,日序,影,法)
        要求(all(q==商 for 实,率,q,刻 in 表),'正推的商与合成参数不同')
        要求(len({刻 for 实,率,q,刻 in 表})==1,'同组有异刻')
        for k,(实,率,q,刻) in enumerate(表,1):
            日,时=报时(刻)
            结果.append([商,法,k,实,率,q,日,刻-100*日,时])
    return 影,结果

def 快验(处):
    # 先求后比。至此尚未打开完整测日表或原文。
    配对,给出,长,朔,日序,中点,预测=先推()
    日期=日期字(还日(int(中点)-1,长,朔))
    print('七日输入',sorted(给出),'月长',长,'共同中点',中点,'减不足半日落在',日期)
    写表(处/'先推日期.tsv','号 已知与否 九月朔起算 复原日期',[(i,'给出' if i in 给出 else '补出',日序[i],日期字(预测[i])) for i in sorted(预测)])
    完整=读测日(材料/'测日.tsv')
    要求(len(完整)==28 and 预测==完整,'未能完全复原')
    要求(len(配对)==16 and len(set(配对))==16,'配对数异常')
    print('对读测日，补出的',len(预测)-len(给出),'笔月日干支全部相合')
    全历=list(历序(完整))
    要求(全历==[(长,朔,日序)],'全表历序不唯一')
    中点列=核中点(配对,日序)
    写表(处/'中点.tsv','式 实早 实晚 法早 法晚 两端日序和 正午中点',[(k,*e,日序[e[0]]+日序[e[1]],中点列[k-1]) for k,e in enumerate(配对,1)])
    print('实的不同取对数',len({e[:2] for e in 配对}),'法的不同取对数',len({e[2:] for e in 配对}))
    图=配日(配对)
    for i in 日序:
        _,复=图.复原({k:v for k,v in 日序.items() if k!=i})
        要求(复==日序,'撤一日未通过')
    print('逐一遮日通过',len(日序),'次')
    各影=[];各式=[]
    次序=set()
    for 商 in (36,60):
        影,结果=合成正推(配对,日序,中点,商)
        次序.add(tuple(sorted(影,key=影.get)))
        各影.extend((商,i,影[i]) for i in sorted(影))
        各式.extend(结果)
        print('合成商',商,'刻，十六式三商法均报',结果[0][-2],'刻',结果[0][-1])
    要求(len(次序)==1,'合成例次序不一致')
    写表(处/'合成影.tsv','合成商刻 引号 合成影任意单位',各影)
    写表(处/'合成正推.tsv','合成商刻 商法 式 实 法 原商刻 九月朔起日序 日内刻 报时',各式)
    return 图,日序,完整

def 全验(处,图,日序,完整):
    档=Counter()
    可=[]
    for 选 in 图.最小选法():
        值={i:日序[i] for i in 选}
        _,复=图.复原(值)
        要求(复==日序,'七日序复原不符')
        候选=list(历序({i:完整[i] for i in 选}))
        档[len(候选)]+=1
        if len(候选)==1:
            长,朔,锚=候选[0]
            _,复=图.复原(锚)
            要求({i:还日(t,长,朔) for i,t in 复.items()}==完整,'历日重建不符')
            可.append(选)
    要求(len(可)==len(set(可))==2304 and sum(档.values())==49122,'七日组合数改变')
    写表(处/'七日选法.tsv','一 二 三 四 五 六 七',sorted(可))
    写表(处/'月序歧义.tsv','仅凭七笔的月序种数 日期组合数',sorted(档.items()))
    print('七日序选法',sum(档.values()),'其中单靠七个历日即可先定月长的选法',len(可))
    回执=[]
    for 号 in sorted(日序):
        for 偏 in range(-60,61):
            if not 偏:continue
            变=日序.copy()
            变[号]+=偏
            命中=list(图.找单差(变))
            要求(命中==[(号,日序[号])],f'未唯一检出 {号} {偏}')
            回执.append((号,偏,变[号],*命中[0]))
    写表(处/'单日扰动.tsv','试动号 试动日数 试动后日序 定位号 候选原日序',回执)
    print('单笔日序试移全部定位',len(回执),'次，未提供原日序表给定位函数')
    # 一组三笔协同平移，构成零残差反例。再改其中两笔，单误法会指向另一笔。
    假=日序.copy()
    for i,s in ((73,1),(74,-1),(75,-1)):
        假[i]+=s
    要求(图.复原(假)[1]==假 and not list(图.找单差(假)),'三笔反例失效')
    假[73]=日序[73]
    要求(list(图.找单差(假))==[(73,日序[73]+1)],'两笔反例失效')
    print('反例通过。联动74、75可使只查单误的方法误指73，三笔联动还能不留矛盾。')

if __name__=='__main__':
    解析=argparse.ArgumentParser(description='望天 · 己卯冬验气')
    解析.add_argument('--全验',action='store_true',help='穷举七日选法，另作单日扰动和多日反例')
    解析.add_argument('--输出',type=Path,default=材料.parent/'验算')
    参数=解析.parse_args()
    参数.输出.mkdir(parents=True,exist_ok=True)
    基础=快验(参数.输出)
    if 参数.全验:全验(参数.输出,*基础)
