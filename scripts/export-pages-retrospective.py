#!/usr/bin/env python3
"""Build the public report from the full local report and its approved stills."""

from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "制作复盘"
ASSETS = ROOT / "site-assets"
PRIVATE = "https://github.com/VVVHarry/tokyo-before-first-light"
TRACKED = set(
    subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    .decode("utf-8")
    .split("\0")
)

ASSETS.mkdir(exist_ok=True)
content = (SOURCE / "index.html").read_text(encoding="utf-8")

site_css = """
<style>
.published-top{background:#18231d;color:#f9f6e9;padding:.65rem 0;border-bottom:1px solid #42564b;font-size:.9rem}
.published-top .wrap{display:flex;gap:1rem;justify-content:space-between}
.published-top a{color:#f9f6e9;text-underline-offset:.15em}
.clip img{display:block;width:100%;height:auto;background:var(--night)}
.proof svg,.proof-diagram{display:block;width:100%;height:auto}
.proof .public-diagram{grid-column:span 2}
.kk-square{border:0;border-radius:8%;background:#1769ac;color:white}
.local-source{color:var(--muted)}
</style>
"""
content = content.replace("</head>", site_css + "</head>", 1)
content = content.replace(
    '<header class="hero">',
    '<div class="published-top"><div class="wrap"><a href="index.html">← 项目首页</a>'
    '<a href="proposal.html">构思报告</a></div></div><header class="hero">',
    1,
)
content = content.replace("以下每项先说原因、怎么解决、能修到什么程度。按你指定的", "以下每项先说原因、修复办法和可修范围。按指定的")
content = content.replace("你在不到 5,000 帧时请 DeepSeek 介入。", "制作方在不到 5,000 帧时请 DeepSeek 介入。")
content = content.replace("DeepSeek 的归属采用你的补充。", "DeepSeek 的归属来自制作方补充。")
content = content.replace("比用户计时多约", "比委托方提供的计时多约")

def clip_image(match):
    path, description = match.groups()
    return (
        f'<a href="{path}"><img src="{path}" width="1024" height="346" '
        f'loading="lazy" alt="{description}"></a>'
    )

content, clips = re.subn(
    r'<video [^>]*poster="([^"]+)"[^>]*aria-label="([^"]+)"[^>]*></video>',
    clip_image,
    content,
)
assert clips == 3
content = content.replace("   if(!selected)panel.querySelector('video').pause();\n", "")
content = content.replace("查看同一批帧", "查看对照静帧")
content = content.replace(
    "左边是 AgX 原帧，右边是交付 MP4 的对应帧。左右以同样大小从现有素材裁切，网页视频另行编码。单帧颗粒和断线可在 PNG 中复查，闪动要播放连续帧看。",
    "左边是 AgX 原帧，右边是交付 MP4 的对应帧。线上可查静帧和局部变化记录，连续对照片段保存在完整本地报告。"
)
content = content.replace('<strong>成片</strong>　用户截图。站号在牌面右上。', '<strong>成片样式示意</strong>　蓝色方形底、白字。')
content, squares = re.subn(
    r'<img src="图版/用户反馈-KK02\.png"[^>]*>',
    '<div class="kk-icon kk-square" role="img" aria-label="蓝色方形底、白字 KK02"><span>KK</span><b>02</b></div>',
    content,
)
assert squares == 1

diagrams = [
    (
        "ref-north.webp",
        '''<figure><svg viewBox="0 0 680 277" role="img" aria-label="北品川西口字重和色带的示意">
        <rect width="680" height="277" fill="#e9ece9"/><rect x="31" y="35" width="618" height="207" fill="#fff"/>
        <text x="340" y="151" text-anchor="middle" font-family="Hiragino Sans, sans-serif" font-size="94" font-weight="900" fill="#172229">北品川駅</text>
        <path d="M31 191h618v13H31z" fill="#79c4e8"/><path d="M31 204h618v13H31z" fill="#1e4e87"/>
        </svg><figcaption><strong>实物特征示意</strong>　主字大而重，浅蓝与深蓝带贴接。</figcaption></figure>''',
    ),
    (
        "ref-wave.webp",
        '''<figure><svg viewBox="0 0 680 238" role="img" aria-label="连续的闭合波纹沿银灰车身涂装平贴">
        <defs><pattern id="uniform-loop" width="135" height="55" patternUnits="userSpaceOnUse"><path fill="none" stroke="#344449" stroke-width="4" d="M2 27C27 9 38 9 65 27S108 45 132 27C108 9 95 9 65 27S27 45 2 27Z"/></pattern></defs>
        <path fill="#a8333e" d="M0 0h680v238H0z"/><path fill="#adb8b6" d="M0 85h680v55H0z"/>
        <path fill="url(#uniform-loop)" d="M0 85h680v55H0z"/>
        </svg><figcaption><strong>涂装结构示意</strong>　闭合波纹平贴银灰带并保持节距。图案依实车资料复核。</figcaption></figure>''',
    ),
    (
        "ref-levels-1.webp",
        '''<figure class="shotfig public-diagram"><svg viewBox="0 0 680 285" role="img" aria-label="黄色各停走后方较高道床，橙色快速线靠河在较低处">
        <rect width="680" height="285" fill="#dfe9e5"/>
        <path d="M0 191H680V285H0z" fill="#b8cdbf"/>
        <path d="M40 138L640 90M40 184L640 160" fill="none" stroke="#57685c" stroke-width="5"/>
        <path d="M181 122L385 105" stroke="#9c7320" stroke-width="19" stroke-linecap="round"/>
        <path d="M279 171L483 164" stroke="#aa512d" stroke-width="19" stroke-linecap="round"/>
        <g fill="#172c22" font-family="Hiragino Sans GB, Microsoft YaHei, sans-serif" font-size="20"><text x="40" y="54">后方较高 · 中央・总武各停</text><text x="40" y="248">近河较低 · 中央快速线</text></g>
        </svg><figcaption><strong>轨顶高差示意</strong>　黄车的桥向路基在后方较高处，橙车靠近较低侧的河岸。线位与坡度示意无比例。</figcaption></figure>''',
    ),
    ("ref-levels-2.webp", ""),
]
for filename, illustration in diagrams:
    match = r'<figure[^>]*><a href="图版/' + re.escape(filename) + r'">[^\n]*?</figure>'
    content, count = re.subn(match, lambda _: illustration, content)
    assert count == 1, filename
content = content.replace(
    '实拍可看出分层，无法从两张透视图确定实际高差或坡度。',
    '实拍可看出分层，参考照片无法用来确定准确高差或坡度。'
)
content = content.replace("图 2 的裁切不足以确认具体车号。", "设计资料可用于确认薄膜工艺，具体车号仍需完整侧照。")
content = content.replace("出处保留整张原帧。", "完整原帧在本地工程保存。")
content = content.replace("本地证据与可复查数据", "证据与可复查数据")
content = content.replace(
    "网页绘图与筛选可离线使用。证据链接按现有项目目录相对定位。聊天账本提取保留了制作更新、阶段交付消息和数字凭证，排除续接摘要与工具输出。引用的原日志、JSON 与回执保留原始时区。",
    "网页绘图与筛选可离线使用。代码、取材和已归档资料的链接需要私有仓库权限。完整原帧、轨道参考照片、短视频对照和原始回执留在本地工程。"
)
content = re.sub(r'<li><a href="(?:记录\.json|提取记录\.py)"[^\n]*</li>\n', '', content)

still_dir = ASSETS / "review"
still_dir.mkdir(exist_ok=True)
mapped = {
    match[1] : match[2]
    for match in re.finditer(r'<a href="(\.\./[^"]+\.png)"><img src="图版/([^"]+)"', content)
}
content = content.replace(
    '<a href="../../work/exposure/v06/scans/f04518.png"><img src="图版/bridge.webp"',
    '<a href="site-assets/hijiribashi.webp"><img src="site-assets/hijiribashi.webp"',
)

def rewrite_link(match):
    url, inner = match.groups()
    if url in mapped:
        return f'<a href="图版/{mapped[url]}">{inner}</a>'
    if not url.startswith("../"):
        return match.group(0)
    candidate = (SOURCE / unquote(url)).resolve()
    if candidate.is_relative_to(ROOT):
        relative = candidate.relative_to(ROOT).as_posix()
        if relative in TRACKED:
            return f'<a href="{PRIVATE}/blob/main/{quote(relative)}">{inner}</a>'
    return f'<span class="local-source" title="完整本地工程可查">{inner}（本地）</span>'

content = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', rewrite_link, content, flags=re.DOTALL)
for filename in set(re.findall(r'(?:src|href)="图版/([^"]+)"', content)):
    assert filename.endswith(".webp"), filename
    shutil.copyfile(SOURCE / "图版" / filename, still_dir / filename)
content = content.replace('="图版/', '="site-assets/review/')
shutil.copyfile(SOURCE / "画面抽查.json", still_dir / "motion-metrics.json")
content = content.replace('href="画面抽查.json"', 'href="site-assets/review/motion-metrics.json"')

assert not re.search(r'(?:href|src)="(?:\.\./|file:|/Users/)', content)
assert not re.search(r'<(?:video|audio|iframe)\b', content)
assert 'ref-levels-' not in content and '用户反馈-KK02' not in content
(ROOT / "retrospective.html").write_text(content, encoding="utf-8")
