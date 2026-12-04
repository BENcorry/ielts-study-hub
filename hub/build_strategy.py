#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""通用题型策略页生成器：复用 reading.html 的 CSS + 渲染核心 + 协同层，
注入各科的 DATA、HERO 配置、EXTRA 视图与页脚，产出零外部依赖单文件 HTML。
用法：python3 build_strategy.py <data.json> <out.html>
"""
import json, sys, io, re

TPL = io.open('reading.html', encoding='utf-8').read()

# 切分锚点
DATA_ANCHOR = 'const DATA=['
KEY_ANCHOR = 'const KEY="ielts-reading-v1";'
i_data = TPL.index(DATA_ANCHOR)
i_key = TPL.index(KEY_ANCHOR)
PREFIX = TPL[:i_data]            # head + CSS + header + wrap + footer + <script>
SUFFIX = TPL[i_key:]             # 渲染核心 + 协同层（含 KEY 与 hero 标题）


def js(v):
    return json.dumps(v, ensure_ascii=False, separators=(',', ':'))


def build(cfg):
    # prefix 文案替换
    p = PREFIX
    p = p.replace('<title>阅读题型策略 · 雅思备考工作台</title>',
                  '<title>%s · 雅思备考工作台</title>' % cfg['page_name'])
    p = p.replace('<div class="brand">阅读题型策略<small>IELTS READING STRATEGY · S13 · 16 讲</small></div>',
                  '<div class="brand">%s<small>%s</small></div>' % (cfg['page_name'], cfg['brand_sub']))
    p = p.replace('href="index.html#reading">返回总览', 'href="index.html#%s">返回总览' % cfg['tab'])
    # footer：整段替换 note + 官方依据 li + 来源 li（用标记定位）
    p = re.sub(r'<div class="note"><strong>五 Tab 站点：</strong>.*?</div>\n<h4>原创声明与边界</h4>',
               cfg['footer_note_html'] + '\n<h4>原创声明与边界</h4>', p, flags=re.S)
    p = re.sub(r'(<h4>原创声明与边界</h4>\n<ul>).*?(</ul>\n<h4>官方页面 · 完整来源</h4>)',
               lambda m: m.group(1) + cfg['footer_rules_html'] + m.group(2), p, flags=re.S)
    p = re.sub(r'(<h4>官方页面 · 完整来源</h4>\n<ul>).*?(</ul>\n\n</div></footer>)',
               lambda m: m.group(1) + cfg['footer_sources_html'] + m.group(2), p, flags=re.S)

    # suffix：KEY 与 hero 标题
    s = SUFFIX.replace('const KEY="ielts-reading-v1";', 'const KEY="%s";' % cfg['key'], 1)
    s = s.replace('esc("阅读题型策略")', 'esc(%s)' % js(cfg['page_name']), 1)

    # custom JS：DATA + 附表/EXTRA 逻辑 + HERO 配置
    c = 'const DATA=' + js(cfg['data']) + ';\n'
    c += cfg['extra_js'] + '\n'
    c += 'window.HERO_TEXT=' + js(cfg['hero_text']) + ';\n'
    c += 'window.HERO_DEFAULT=' + js(cfg['hero_default']) + ';\n'
    c += 'window.HERO_PILLS=' + js(cfg['hero_pills']) + ';\n'
    c += 'window.EXTRA_BUTTONS=' + js(cfg['extra_buttons']) + ';\n'
    return p + c + s


if __name__ == '__main__':
    cfg = json.load(io.open(sys.argv[1], encoding='utf-8'))
    out = build(cfg)
    io.open(sys.argv[2], 'w', encoding='utf-8').write(out)
    print('built', sys.argv[2], len(out), 'bytes')
