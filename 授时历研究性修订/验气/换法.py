"""己卯冬换法实验。测日和配对取自工作本，数值实验全用合成影。"""
from itertools import combinations, product
from 验气 import 分, 材料, 读配对, 推至, 核中点, 合成影, 报时
from 选日 import 遮式选日
from 复算 import 写表, 要求
from 省式 import 报刻界

日序 = 遮式选日()[0]
式 = dict(enumerate(读配对(),1))
七日 = tuple(range(76,83))
间隔 = 日序[81]-日序[77]


def 同实组():
    组 = {}
    for n,(a,b,_,_) in 式.items():
        组.setdefault((a,b),[]).append(n)
    return {端:行 for 端,行 in 组.items() if len(行)>1}


换对 = tuple((i,j) for 行 in 同实组().values() for i,j in zip(行,行[1:]))


def 法两端(n):
    """长端、短端。固定方向以保持差分线性，越过零须另查。"""
    a,b,c,d = 式[n]
    return (d,c) if a in (c,d) else (c,d)


def 日差(影,n):
    长,短 = 法两端(n)
    return 影[长]-影[短]


def 比法(影):
    """只对同实邻式的法作差。输入可为一组读数，也可为读数的改变量。"""
    return tuple(日差(影,i)-日差(影,j) for i,j in 换对)


def 单笔(号):
    return {i:分(i==号) for i in 日序}


def 同向(向量):
    首 = next((x for x in 向量 if x),None)
    return tuple(分(x,首) for x in 向量) if 首 else ()


def 比法候选(变化):
    """已知换法差的改变量，仅假设一处非零加性偏读，量和正负均未知。"""
    形 = 同向(变化)
    return [i for i in sorted(日序) if 同向(比法(单笔(i)))==形] if 形 else []


def 合成底影():
    return 合成影(日序,69,分('36.6'))


def 四检(影):
    """对七个日期的任一共同二次式为零。前三项只用相邻日差，末项也用实。"""
    三,四,五,六,七 = (日差(影,n) for n in range(3,8))
    前,后,转 = 四-五,七-六,六-三
    return (前-后,后-转,四+五+六+七-间隔*(前+后),
            4*(影[77]-影[81])-间隔*(六+七-四-五))


def 由商复影(商):
    """日商 q。取 S81=0、D5=1。另两商如有给出也须对得上。"""
    q = {n:分(x) for n,x in 商.items()}
    要求({2,3,5,7,8}<=q.keys()<=set(range(2,9)) and all(0<x<1 for x in q.values()),
         '需给出第2、3、5、7、8式完整日商，均为正且不足一日')
    s = {81:分(0),77:q[5],78:1+q[5],80:1+q[5]-q[2],82:-q[5]/q[7]}
    s[79] = s[80]+q[2]/q[3]
    s[76] = s[77]-(s[77]-s[82])/(1+q[8])
    for n in range(2,9):
        a,b,_,_ = 式[n]
        要求(0 < s[a]-s[b] < 日差(s,n),'复原影差越界')
        要求(n not in q or s[a]-s[b]==q[n]*日差(s,n),'完整商不相容，不能用取整值补影')
    return {i:s[i] for i in 七日}


def 二次影(峰移=分(-9,50),曲率=分(2)):
    """七笔共用一条抛物线，仅作条件实验。横轴零点是两端正午的共同中点。"""
    return {i:10000-曲率*(日序[i]-分(137,2)-峰移)**2 for i in 七日}


def 检列():
    return {i:四检(单笔(i)) for i in 七日}


def 试定位(观测,项数=4,至多=2):
    """只取校验量。逐一试解单列、双列的非零系数，核全部选用的行。"""
    要求(项数 in (2,3,4) and 至多 in (1,2) and len(观测)>=项数,'校验项数不合')
    观测 = tuple(map(分,观测[:项数]))
    if not any(观测):
        return []
    列 = {i:x[:项数] for i,x in 检列().items()}
    结果 = []
    for i,x in 列.items():
        if 同向(观测)==同向(x):
            k = next(k for k,a in enumerate(x) if a)
            结果.append({i:观测[k]/x[k]})
    if 至多==1:
        return 结果
    要求(项数>=3,'只用两项不试解双笔')
    for i,j in combinations(七日,2):
        x,y = 列[i],列[j]
        for k,l in combinations(range(项数),2):
            行列式 = x[k]*y[l]-x[l]*y[k]
            if 行列式:
                u = (观测[k]*y[l]-观测[l]*y[k])/行列式
                v = (x[k]*观测[l]-x[l]*观测[k])/行列式
                if u and v and all(a*u+b*v==c for a,b,c in zip(x,y,观测)):
                    结果.append({i:u,j:v})
                break
    return 结果


def 原商(影):
    return {n:(影[a]-影[b])/日差(影,n) for n,(a,b,_,_) in 式.items() if 2<=n<=8}


def 改影(影,误):
    return {i:x+误.get(i,0) for i,x in 影.items()}


def 行列式(行):
    if len(行)==1:
        return 行[0][0]
    return sum((-1)**i*x*行列式([r[:i]+r[i+1:] for r in 行[1:]]) for i,x in enumerate(行[0]))


def 检七日(处):
    列 = 检列()
    for 次 in (0,1,2):
        要求(not any(四检({i:日序[i]**次 for i in 七日})),'未消共同二次式')
    行 = []
    for i,值 in 列.items():
        选 = [试定位(值,k,1) for k in (2,3,4)]
        行.append((i,*值,*('、'.join(str(next(iter(x))) for x in 组) for 组 in 选)))
    写表(处/'七日四检.tsv','笔号 前后曲率差 后段三阶差 日差合检 实法合检 仅前二项 仅前三项 全四项',行)
    子式 = [('、'.join(map(str,组)),行列式([列[n] for n in 组])) for 组 in combinations(七日,4)]
    要求(len(子式)==35 and all(v for _,v in 子式),'四列不独立')
    写表(处/'七日四列.tsv','笔号 四阶行列式',子式)
    证 = []
    for 峰,曲率 in [(分('-0.18'),分(2)),(分('-0.24'),分('1.5'))]:
        基 = 二次影(峰,曲率)
        for 数 in (1,2):
            for 组 in combinations(七日,数):
                for 偏 in product((分(-1),分(-1,10),分(1,10),分(1)),repeat=数):
                    误 = dict(zip(组,偏))
                    影 = 改影(基,误)
                    观测 = 四检(影)
                    要求(试定位(观测)==[误],'四检未复原')
                    商 = 原商(影)
                    复 = 由商复影({n:商[n] for n in (2,3,5,7,8)})
                    单位 = 日差(影,5)
                    要求(all(复[i]==(影[i]-影[81])/单位 for i in 七日),'五商未复原相对影长')
                    要求(试定位(四检(复))==[{i:e/单位 for i,e in 误.items()}],'五商未恢复相对偏读')
                    证.append((峰,曲率,'、'.join(map(str,组)),'、'.join(map(str,偏)),*观测,单位))
    写表(处/'七日注偏.tsv','峰移 曲率系数 注偏笔号 偏量 前后曲率差 后段三阶差 日差合检 实法合检 第五法',证)
    print(f'二次影条件试验，直接用影和只用五个完整商各核 {len(证)} 组。此模型不能解释原5、7同报目标刻。')


def 对照试验(处):
    基 = 合成底影()
    对 = []
    for i,j in 换对:
        a,b = 式[i][:2]
        要求((a,b)==式[j][:2],'换法两实不合')
        对.append((i,j,a,b,*法两端(i),*法两端(j)))
    写表(处/'同实换法.tsv','前式 后式 实长 实短 前法长 前法短 后法长 后法短',对)
    列表 = []
    for i in sorted(日序):
        列 = 比法(单笔(i))
        候 = 比法候选(列)
        类 = '可定位' if len(候)==1 else '仅能分组' if 候 else '换法差不可见'
        列表.append((i,*列,类,'、'.join(map(str,候)) or '—'))
    写表(处/'换法单笔.tsv','笔号 '+' '.join(f'法{i}减法{j}' for i,j in 换对)+' 结论 候选笔',列表)
    试 = [('全表加五',{i:5 for i in 日序}),
         ('两笔同减五',{86:-5,87:-5}),
         ('全表同比放大百分之一',{i:基[i]/100 for i in 日序}),
         ('冬后全加二',{i:2 for i in 日序 if 日序[i]>=69}),
         ('逐日加百分之一',{i:(t-分(137,2))/100 for i,t in 日序.items()})]
    试.extend((f'单笔{i}偏{e}',{i:e}) for i in sorted(日序) for e in (分(-1),分(-1,10),分(1,10),分(1)))
    记录 = []
    全表 = []
    组 = list(同实组().values())
    for 名,误 in 试:
        s = 改影(基,误)
        变化 = tuple(a-b for a,b in zip(比法(s),比法(基)))
        要求(all(日差(s,n)>0 for n in 式),'日差反向')
        for 法 in 报刻界:
            核 = 推至(式.values(),日序,s,法)
            刻 = [报时(x[3])[1] for x in 核]
            动 = [n for n,(_,_,q,_) in enumerate(核,1) if q!=分('36.6')]
            异 = sum(len({刻[n-1] for n in 行})>1 for 行 in 组)
            原异 = sum(len({核[n-1][2] for n in 行})>1 for 行 in 组)
            记录.append((名,法,*变化,len(动),原异,异,刻.count('戌初二刻'),len(set(刻))))
            for n,(实,率,商,积) in enumerate(核,1):
                全表.append((名,法,n,实,率,商,积-6800,刻[n-1]))
    写表(处/'换法试误.tsv','情形 商法 '+' '.join(f'法{i}减法{j}改变量' for i,j in 换对)+
       ' 原商改变式数 同实异商组数 同实异刻组数 仍报二刻式数 报刻种数',记录)
    写表(处/'换法逐算.tsv','情形 商法 式 实 法 原商刻 日内刻 报刻',全表)
    print('同实组',组,'共',len(换对),'项换法差。',len(试),'种注偏，三法逐算',len(全表),'行。')


def 出表(处):
    处.mkdir(parents=True,exist_ok=True)
    要求(set(核中点(式.values(),日序))=={69} and 间隔==41,'日期或间隔有变')
    对照试验(处)
    检七日(处)


if __name__=='__main__':
    出表(材料.parent/'验算')
