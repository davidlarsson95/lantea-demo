# Lantea IPTV demo source

A small test source for reviewing **Lantea IPTV**, an IPTV player for LG webOS TVs. It contains no
copyrighted channels: only public test streams published by their owners for player testing, and
films the Blender Foundation releases under Creative Commons licenses.

- Playlist (M3U): https://davidlarsson95.github.io/lantea-demo/demo.m3u
- Programme guide (XMLTV): https://davidlarsson95.github.io/lantea-demo/guide.xml — covers 30 Nov 2026 to 01 Mar 2027 (UTC)

In Lantea: **Add M3U playlist**, enter the playlist URL. The guide URL is optional (Advanced options).

## Sources and credits

- **Lantea Test Live 1**: Akamai public HLS live test stream — https://cph-p2p-msl.akamaized.net/hls/live/2000341/test/master.m3u8
- **Lantea Test Live 2**: Unified Streaming public live demo — https://demo.unified-streaming.com/k8s/live/stable/live.isml/.m3u8
- **Lantea Test HLS**: Apple HLS example stream (bipbop 16:9) — https://devstreaming-cdn.apple.com/videos/streaming/examples/bipbop_16x9/bipbop_16x9_variant.m3u8
- **Lantea Test fMP4**: Apple HLS advanced example stream (fMP4) — https://devstreaming-cdn.apple.com/videos/streaming/examples/img_bipbop_adv_example_fmp4/master.m3u8
- **Big Buck Bunny** (2008): (c) Blender Foundation, www.bigbuckbunny.org, CC BY 3.0; HLS copy by Mux test streams — https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8
- **Tears of Steel** (2012): (c) Blender Foundation, mango.blender.org, CC BY 3.0; HLS copy by Unified Streaming demo — https://demo.unified-streaming.com/k8s/features/stable/video/tears-of-steel/tears-of-steel.ism/.m3u8
- **Sintel (Trailer)** (2010): (c) Blender Foundation, durian.blender.org, CC BY 3.0 — https://download.blender.org/durian/trailer/sintel_trailer-720p.mp4
- **Elephants Dream** (2006): (c) Blender Foundation, orange.blender.org, CC BY 2.5 — https://download.blender.org/ED/elephantsdream-720-h264-st-aac.mov

Artwork in `art/` was made for this demo. The Blender films are credited above as their licenses require.
Rebuild with `python build.py [days]` to extend the guide.
