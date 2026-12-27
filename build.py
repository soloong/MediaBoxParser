"""Build the self-contained Pages site and the separate sample download."""
from base64 import b64encode
from html import escape
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
site = root / 'docs'
site.mkdir(exist_ok=True)
text = (root / 'template.html').read_text(encoding='utf-8')
for key, name in [('__CORE__', 'parser.js'), ('__APP__', 'app.js'), ('__ENGINE__', 'inspector.js'), ('__PLAYER__', 'playback.js'), ('__RAWUI__', 'raw-ui.js')]:
    assert key in text, key
    text = text.replace(key, (root / name).read_text(encoding='utf-8'))
for key, name in [('__SAMPLE__', 'lab-signal.mp4'), ('__FLOWER__', 'flower.mp4'), ('__POSTER__', 'flower-poster.jpg'), ('__AVC__', 'flower.h264'), ('__HEVC__', 'flower.h265'), ('__YUV__', 'flower-160x90-i420.yuv'), ('__WEBMF__', 'flower-preview.webm'), ('__WEBML__', 'lab-preview.webm'), ('__WEBMH__', 'hevc-preview.webm'), ('__WEBMA__', 'avc-preview.webm')]:
    assert key in text, key
    text = text.replace(key, b64encode((root / name).read_bytes()).decode('ascii'))
license_text = (root / 'LICENSE').read_text(encoding='utf-8')
media_text = (root / 'MEDIA-SOURCES.txt').read_text(encoding='utf-8')
text = text.replace('</footer>', '<details><summary>开源许可与素材来源</summary><pre style="white-space:pre-wrap;overflow-wrap:anywhere">' + escape(license_text + '\n' + media_text) + '</pre></details></footer>')
(site / 'index.html').write_text(text, encoding='utf-8')
(site / '.nojekyll').write_bytes(b'')
print('Built docs/index.html:', len(text.encode('utf-8')), 'bytes')
assert (root / 'flower-160x90-i420.yuv').stat().st_size == 150 * 160 * 90 * 3 // 2
with ZipFile(root / 'MediaBoxParser-samples.zip', 'w', compression=ZIP_DEFLATED) as archive:
    for name in ['flower.mp4', 'flower.h264', 'flower.h265', 'flower-160x90-i420.yuv']:
        archive.write(root / name, name)
    archive.writestr('SOURCE.txt', media_text)
