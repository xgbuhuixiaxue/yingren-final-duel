import html
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()


def keep_script(m):
    attrs, body = m.group(1), m.group(2)
    if 'peerjs' in attrs or 'Game Script' in body:
        return m.group(0)
    return ''


# 去掉平台注入的统计 / 运行时脚本，只保留游戏本体脚本与 PeerJS
s = re.sub(r'<script\b([^>]*)>(.*?)</script>\s*', keep_script, s, flags=re.S)
# 去掉平台注入的 base / og 元信息 / inspector 标记
s = re.sub(r'<base\b[^>]*>', '', s)
s = re.sub(r'<meta\s+property="og:[^"]*"[^>]*>', '', s)
s = re.sub(r'\sdata-inspector-id="[^"]*"', '', s)

if '影忍：终末对决' not in s or 'Game Script' not in s:
    raise SystemExit('game source check failed')
open(dst, 'w', encoding='utf-8').write(s)
print('cleaned html written:', len(s), 'chars')
