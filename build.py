"""Builds the Lantea IPTV review/demo source: an extended M3U, a rolling XMLTV guide and artwork.

All streams are public test streams published by their owners for player testing, or films the
Blender Foundation releases under Creative Commons Attribution. Run again to extend the guide:
    python build.py [days]          (default 90 days from today, UTC)
"""
import datetime as dt, os, sys
from xml.sax.saxutils import escape, quoteattr
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://davidlarsson95.github.io/lantea-demo"
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 90
FONT = "C:/Windows/Fonts/bahnschrift.ttf"

LIVE = [
    {"id": "demo-live-1", "name": "Lantea Test Live 1", "code": "L1", "color": (34, 120, 140),
     "url": "https://cph-p2p-msl.akamaized.net/hls/live/2000341/test/master.m3u8",
     "credit": "Akamai public HLS live test stream", "titles": ["Live Test Signal", "Continuous Live Feed", "Live Stream Check"]},
    {"id": "demo-live-2", "name": "Lantea Test Live 2", "code": "L2", "color": (120, 80, 160),
     "url": "https://demo.unified-streaming.com/k8s/live/stable/live.isml/.m3u8",
     "credit": "Unified Streaming public live demo", "titles": ["Live Clock", "Live Demo Feed", "Studio Clock"]},
    {"id": "demo-live-3", "name": "Lantea Test HLS", "code": "H1", "color": (40, 140, 100),
     "url": "https://devstreaming-cdn.apple.com/videos/streaming/examples/bipbop_16x9/bipbop_16x9_variant.m3u8",
     "credit": "Apple HLS example stream (bipbop 16:9)", "titles": ["Adaptive Bitrate Test", "Picture and Sound Test", "Bitrate Ladder"]},
    {"id": "demo-live-4", "name": "Lantea Test fMP4", "code": "F4", "color": (200, 120, 60),
     "url": "https://devstreaming-cdn.apple.com/videos/streaming/examples/img_bipbop_adv_example_fmp4/master.m3u8",
     "credit": "Apple HLS advanced example stream (fMP4)", "titles": ["Advanced HLS Test", "Multi-Audio Test", "fMP4 Segment Test"]},
]
MOVIES = [
    {"name": "Big Buck Bunny", "group": "Open Movies", "year": "2008", "colors": [(40, 90, 40), (230, 200, 90)],
     "url": "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8", "hls": True,
     "credit": "(c) Blender Foundation, www.bigbuckbunny.org, CC BY 3.0; HLS copy by Mux test streams"},
    {"name": "Tears of Steel", "group": "Open Movies", "year": "2012", "colors": [(20, 30, 50), (90, 170, 220)],
     "url": "https://demo.unified-streaming.com/k8s/features/stable/video/tears-of-steel/tears-of-steel.ism/.m3u8", "hls": True,
     "credit": "(c) Blender Foundation, mango.blender.org, CC BY 3.0; HLS copy by Unified Streaming demo"},
    {"name": "Sintel (Trailer)", "group": "Open Movies", "year": "2010", "colors": [(50, 20, 20), (230, 120, 60)],
     "url": "https://download.blender.org/durian/trailer/sintel_trailer-720p.mp4", "hls": False,
     "credit": "(c) Blender Foundation, durian.blender.org, CC BY 3.0"},
    {"name": "Elephants Dream", "group": "Open Movies", "year": "2006", "colors": [(30, 25, 40), (200, 160, 110)],
     "url": "https://download.blender.org/ED/elephantsdream-720-h264-st-aac.mov", "hls": False,
     "credit": "(c) Blender Foundation, orange.blender.org, CC BY 2.5"},
]

def slug(text):
    return "".join(ch if ch.isalnum() else "-" for ch in text.lower()).strip("-").replace("--", "-")

def logo(code, color, path):
    size = 256
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([8, 8, size - 8, size - 8], radius=56, fill=color + (255,))
    font = ImageFont.truetype(FONT, 104)
    box = d.textbbox((0, 0), code, font=font)
    d.text(((size - (box[2] - box[0])) / 2 - box[0], (size - (box[3] - box[1])) / 2 - box[1]), code, font=font, fill="white")
    img.save(path, optimize=True)

def poster(name, colors, path):
    w, h = 400, 600
    img = Image.new("RGB", (w, h), colors[0])
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse([60, 120, 340, 400], fill=colors[1])
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.8)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 430, w, h], fill=tuple(int(c * 0.3) for c in colors[0]))
    font = ImageFont.truetype(FONT, 44)
    words, lines, line = name.upper().split(), [], ""
    for word in words:
        trial = (line + " " + word).strip()
        if d.textlength(trial, font=font) > w - 50 and line:
            lines.append(line); line = word
        else:
            line = trial
    lines.append(line)
    y = 470 if len(lines) == 1 else 450
    for text in lines:
        d.text(((w - d.textlength(text, font=font)) / 2, y), text, font=font, fill=(245, 240, 230))
        y += 52
    img.save(path, optimize=True)

os.makedirs(os.path.join(HERE, "art"), exist_ok=True)
lines = ["#EXTM3U"]
for channel in LIVE:
    file = f"art/logo-{slug(channel['name'])}.png"
    logo(channel["code"], channel["color"], os.path.join(HERE, file))
    lines += [f'#EXTINF:-1 tvg-id="{channel["id"]}" tvg-name="{channel["name"]}" tvg-logo="{BASE}/{file}" group-title="Test Channels",{channel["name"]}',
              channel["url"]]
for movie in MOVIES:
    file = f"art/poster-{slug(movie['name'])}.png"
    poster(movie["name"], movie["colors"], os.path.join(HERE, file))
    lines += [f'#EXTINF:-1 media-type="movie" tvg-logo="{BASE}/{file}" group-title="{movie["group"]}",{movie["name"]}', movie["url"]]
open(os.path.join(HERE, "demo.m3u"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

start = dt.datetime.now(dt.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0) - dt.timedelta(days=1)
end = start + dt.timedelta(days=DAYS + 1)
stamp = lambda t: t.strftime("%Y%m%d%H%M%S +0000")
xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<tv generator-info-name="Lantea demo builder">']
for channel in LIVE:
    xml.append(f'<channel id="{channel["id"]}"><display-name>{escape(channel["name"])}</display-name>'
               f'<icon src={quoteattr(BASE + "/art/logo-" + slug(channel["name"]) + ".png")}/></channel>')
for index, channel in enumerate(LIVE):
    t, k = start, index
    lengths = [60, 30, 90, 60]
    while t < end:
        length = dt.timedelta(minutes=lengths[(k + index) % 4])
        title = channel["titles"][k % 3]
        xml.append(f'<programme start="{stamp(t)}" stop="{stamp(t + length)}" channel="{channel["id"]}">'
                   f'<title lang="en">{escape(title)}</title><desc lang="en">{escape(channel["credit"])}. Test programme listing for reviewing Lantea IPTV.</desc></programme>')
        t += length
        k += 1
xml.append("</tv>")
open(os.path.join(HERE, "guide.xml"), "w", encoding="utf-8", newline="\n").write("\n".join(xml) + "\n")

credits = "\n".join(f"- **{c['name']}**: {c['credit']} — {c['url']}" for c in LIVE) + "\n" + \
          "\n".join(f"- **{m['name']}** ({m['year']}): {m['credit']} — {m['url']}" for m in MOVIES)
readme = f"""# Lantea IPTV demo source

A small test source for reviewing **Lantea IPTV**, an IPTV player for LG webOS TVs. It contains no
copyrighted channels: only public test streams published by their owners for player testing, and
films the Blender Foundation releases under Creative Commons licenses.

- Playlist (M3U): {BASE}/demo.m3u
- Programme guide (XMLTV): {BASE}/guide.xml — covers {start:%d %b %Y} to {end:%d %b %Y} (UTC)

In Lantea: **Add M3U playlist**, enter the playlist URL. The guide URL is optional (Advanced options).

## Sources and credits

{credits}

Artwork in `art/` was made for this demo. The Blender films are credited above as their licenses require.
Rebuild with `python build.py [days]` to extend the guide.
"""
open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n").write(readme)
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lantea IPTV demo source</title><style>body{{margin:0;background:#0A0D10;color:#EDE8DE;font:17px/1.6 system-ui,sans-serif}}
main{{max-width:760px;margin:0 auto;padding:56px 24px}}code{{background:#1A232A;padding:2px 6px;border-radius:4px}}a{{color:#6FD6C8}}li{{color:#C9CED2;margin:6px 0}}</style></head>
<body><main><h1>Lantea IPTV demo source</h1><p>A test source for reviewing Lantea IPTV. It contains only public test streams and Creative Commons films.</p>
<p>Playlist: <code>{BASE}/demo.m3u</code><br>Guide (optional): <code>{BASE}/guide.xml</code></p><h2>Credits</h2><ul>
{"".join(f"<li><strong>{escape(c['name'])}</strong>: {escape(c['credit'])}</li>" for c in LIVE)}
{"".join(f"<li><strong>{escape(m['name'])}</strong> ({m['year']}): {escape(m['credit'])}</li>" for m in MOVIES)}
</ul></main></body></html>
"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8", newline="\n").write(page)
print(f"{len(LIVE)} channels, {len(MOVIES)} movies, guide {start:%Y-%m-%d} to {end:%Y-%m-%d}, {os.path.getsize(os.path.join(HERE, 'guide.xml')) // 1024} KB")
