"""离线页只带两套底影、日序、原式和删式统计。逐笔排查由浏览器重算。"""
import json
from 换法排查 import 两底
from 换法 import 材料,日序,式,换对
from 验气 import 读测日,日期字,读表


def 制图():
    卷=材料.parent
    日期=读测日(材料/'测日.tsv')
    底={}
    for 名,影 in 两底().items():
        单位=10**6
        if any((x*单位/100).denominator!=1 for x in 影.values()):
            raise ValueError('请调整页面的整数尺度')
        底[名]={i:int(x*单位) for i,x in 影.items()}
    比较={}
    for 名,法,留,合,多,独 in 读表(卷/'验算/撤换法.tsv'):
        比较.setdefault(名+法,[]).append([留,int(独)])
    内容={'底':底,'式':式,'序':日序,'日':{i:日期字(x) for i,x in 日期.items()},'换':换对,'删':比较}
    网=(材料/'换法图样.txt').read_text(encoding='utf-8')
    (卷/'换法·试误.html').write_text(网.replace('/*数据*/',json.dumps(内容,ensure_ascii=False)),encoding='utf-8')


if __name__=='__main__':
    制图()
