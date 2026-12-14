"""省式离线页。只嵌入配对、检验方案和合成影，商与报刻留给浏览器。"""
import json
from math import lcm
from 验气 import 材料, 读表, 分, 日期字, 读测日
from 省式 import 取式


def 制图():
    卷=材料.parent
    处=卷/'验算'
    日期=读测日(材料/'测日.tsv')
    def 同尺度(列):
        数=list(map(分,列))
        单位=lcm(*(x.denominator for x in 数))
        整={i:int(v*单位) for i,v in zip(sorted(日期),数,strict=True)}
        if max(整.values())*100000>=2**53:
            raise ValueError('整数范围不足')
        return [单位,整]
    组={str(k):dict(例={},未定={},留=[],夹={},精商=[]) for k in (16,22)}
    for k,例,*列 in 读表(处/'单式偏刻影.tsv'):
        组[k]['例'][例]=同尺度(列)
    for k,a,b,c,*列 in 读表(处/'影序未定.tsv'):
        组[k]['未定'][a+b+c]=同尺度(列)
    for k,数,留,省 in 读表(处/'同刻最少式.tsv'):
        组[k]['留']=留.split('、')
        for n in 省.split('、'):
            组[k]['夹'][n]=[]
    for k,i,j,n,*_ in 读表(处/'夹商恒等式.tsv'):
        if {i,j}<=set(组[k]['留']):
            组[k]['夹'][n]=[i,j]
    for k,_,_,留 in 读表(处/'完整商最少式.tsv'):
        组[k]['精商'].append([n for n in 取式(k=='22') if n not in 留.split('、')])
    内容={'组':组,'式':取式(True),'日':{i:日期字(v) for i,v in 日期.items()},
        '界':{法:值 for 法,*值 in 读表(处/'丁丑己丑影差界.tsv')},
        '排':[x.split('、') for 条件,x in 读表(处/'影序最少式.tsv') if 条件=='同刻区间']}
    网=(材料/'省式图样.txt').read_text(encoding='utf-8')
    (卷/'省式·同刻.html').write_text(网.replace('/*数据*/',json.dumps(内容,ensure_ascii=False)),encoding='utf-8')


if __name__=='__main__':
    制图()
