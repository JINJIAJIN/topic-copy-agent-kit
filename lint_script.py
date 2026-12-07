#!/usr/bin/env python3
"""黄蒸线文案扫描：定稿送审前必跑。扫两类——硬禁（命中即不过）与提醒（人工看一眼）。
用法: python3 lint_script.py <定稿.md> [更多文件...]  退出码: 有硬禁=1, 干净=0"""
import re, sys

HARD = {
    '点差裸用（换「买卖价之间那道缝」）': r'点差',
    '死字（换「先定下来/先封顶/写下来」）': r'死',
    '死亡意象': r'验尸|尸体|死法|爆仓现场',
    '追损词族': r'翻本|报复性|翻回来|越跌越买|越跌越补|加仓|补仓',
    '承诺收益': r'稳赚|保本|必赚|保证盈利|稳赢',
    '导流红线': r'开户|入金|跟单|喊单|微信号|加我微信|私信我',
    '产品名（只说「有一个这样的策略」）': r'QQX|Gold Reaper|ApexBreakout|XANDER|吞金兽',
}
WARN = {
    '赢/输（拆解类只讲红绿）': r'赢|输',
    '赚/亏（讲红绿，引用原话除外）': r'赚|亏',
    '预测行情': r'必涨|必跌|肯定涨|一定跌',
}

def scan(path):
    hard_hits, warn_hits = [], []
    lines = open(path, encoding='utf-8').read().splitlines()
    # 只扫正文与发布件：文件头元数据（结构速记等）不是上屏/上口文字，不扫。
    for i, ln in enumerate(lines):
        if ln.startswith('## 正文'):
            lines = lines[i:]
            break
    for i, line in enumerate(lines, 1):
        for name, pat in HARD.items():
            for m in re.finditer(pat, line):
                hard_hits.append(f'  L{i} [{name}] …{line.strip()[:40]}…')
        for name, pat in WARN.items():
            for m in re.finditer(pat, line):
                warn_hits.append(f'  L{i} [{name}] …{line.strip()[:40]}…')
    return hard_hits, warn_hits

def main():
    if len(sys.argv) < 2:
        print('用法: lint_script.py <定稿.md>'); return 2
    bad = 0
    for path in sys.argv[1:]:
        h, w = scan(path)
        print(f'== {path}')
        if h:
            bad = 1
            print('硬禁命中（不过，改完再送）:'); [print(x) for x in h]
        if w:
            print('提醒（人工确认是否引用原话/语境许可）:'); [print(x) for x in w]
        if not h and not w:
            print('干净。')
    return bad

if __name__ == '__main__':
    sys.exit(main())
