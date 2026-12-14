"""只把日期、原式编号与合成影写入离线页，浏览器自行算商。"""
import json
from math import lcm
from 验气 import 读表, 读测日, 分, 材料, 日期字
from 选日 import 遮式选日

def 制图():
    卷=材料.parent
    处=卷/'验算'
    序,_,_=遮式选日()
    日期=读测日(材料/'测日.tsv')
    数=[list(map(分,row[1:])) for row in 读表(处/'六式合成影.tsv')]
    单位=lcm(*(x.denominator for row in 数 for x in row))
    号=list(map(int,(处/'六式合成影.tsv').read_text().splitlines()[0].split()[1:]))
    影=[{n:int(x*单位) for n,x in zip(号,row)} for row in 数]
    if max(max(row.values()) for row in 影)*100000>=2**53:
        raise ValueError('页面整数范围不足')
    写入={'t':序,'label':{n:日期字(v) for n,v in 日期.items()},
          'eq':{n:list(map(int,e)) for n,*e in 读表(处/'选日对书.tsv')},
          'sh':影,'unit':单位}
    网=(材料/'选日图样.txt').read_text(encoding='utf-8')
    (卷/'选日·六式.html').write_text(网.replace('/*数据*/',json.dumps(写入,ensure_ascii=False)),encoding='utf-8')

if __name__=='__main__':制图()
