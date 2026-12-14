"""制成独立网页。浏览器重新解算，不内置冬至日刻和21个留验日期。"""
from 验气 import 材料,读测日,读配对,读表
import json
def 制图(文件):
    给出=读测日(材料/'仅七日.tsv')
    表={'input':给出,'p':读配对(),'lines':[r[5] for r in 读表(材料/'配对.tsv')]}
    模板=材料/'图样.txt'
    文件.write_text(模板.read_text(encoding='utf-8').replace('/*输入*/',json.dumps(表,ensure_ascii=False)),encoding='utf-8')
if __name__=='__main__':制图(材料.parent/'望天·验气.html')
