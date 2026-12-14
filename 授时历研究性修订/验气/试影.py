"""同台同器的中晷表。可另传自己的配对表，日序以同一当地历日为基准。"""
import argparse
from 验气 import 分, Path, 材料, 报时, 读表, 读配对, 推至

def 读影(路径):
    组,日,影=set(),{},{}
    for 行 in 读表(路径):
        if len(行)!=7:
            raise ValueError('应有七列，参阅材料/合成示例.tsv')
        号,序,值,台,器,单位,来源=map(str.strip,行)
        if not all((台,器,单位,来源)):
            raise ValueError('需注明台、器、单位、来源类别')
        i=int(号)
        if i in 日 or int(序) in 日.values():
            raise ValueError('同一日只能给一笔，复引请共用原编号')
        组.add((台,器,单位,来源))
        影[i]=分(值)
        日[i]=int(序)
    if len(组)!=1:
        raise ValueError('请将每个观测地、仪器、单位和来源类别分别成表')
    return 组.pop(),日,影

def 调用(路径,取法,商法):
    信息,序,影=读影(路径)
    配对=读配对(取法)
    if not 配对:
        raise ValueError('配对表为空')
    for a,b,c,d in 配对:
        if not {a,b,c,d}<=序.keys() or a==b or c==d or len({a,b,c,d})!=3:
            raise ValueError(f'须为共享一笔的三日取法，检查编号 {a,b,c,d}')
        if (a in (c,d) and 影[c]>=影[d]) or (b in (c,d) and 影[c]<=影[d]):
            raise ValueError(f'相邻日影方向不合冬至前增后减的取法 {a,b,c,d}')
    return 信息,推至(配对,序,影,商法)

if __name__=='__main__':
    解析=argparse.ArgumentParser(description='同台同器冬至测影试推，固定配对，不自动择优')
    解析.add_argument('输入',nargs='?',type=Path,default=材料/'合成示例.tsv')
    解析.add_argument('--取法',type=Path,default=材料/'配对.tsv')
    解析.add_argument('--商法',choices=['留余','截商','近商'],default='留余')
    参数=解析.parse_args()
    try:
        信息,表=调用(参数.输入,参数.取法,参数.商法)
    except (ValueError,OSError,ZeroDivisionError) as 异:
        解析.error(str(异))
    print(*信息,参数.商法,sep=' / ')
    print('式','晷差','一日差','原商刻','相对日序','日内刻','报时',sep='\t')
    for k,(实,法,商,积) in enumerate(表,1):
        序,时=报时(积)
        print(k,实,法,商,序,积-100*序,时,sep='\t')
