# How the run worked: P79_08_79_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_08_79_160

Page: cote 79, scan 160. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: P06 (none (G02 x0.74)).

## The log

```
2026-12-01 18:42:58 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=16
2026-12-02 07:59:21 UTC  CROP  P01 P01_c01.jpg scan_box=513,61,804,158 size=700x233
2026-12-02 07:59:21 UTC  CROP  P02 P02_c01.jpg scan_box=492,181,661,262 size=700x336
2026-12-02 07:59:21 UTC  CROP  P03 P03_c01.jpg scan_box=1347,155,1558,246 size=700x302
2026-12-02 07:59:21 UTC  CROP  P04 P04_c01.jpg scan_box=629,335,912,435 size=700x247
2026-12-02 07:59:21 UTC  CROP  P05 P05_c01.jpg scan_box=265,447,403,542 size=700x482
2026-12-02 07:59:21 UTC  CROP  P07 P07_c01.jpg scan_box=614,652,1220,782 size=700x150
2026-12-02 07:59:22 UTC  CROP  P09 P09_c01.jpg scan_box=825,875,1372,982 size=700x137
2026-12-02 07:59:22 UTC  CROP  P10 P10_c01.jpg scan_box=434,981,596,1077 size=700x415
2026-12-02 07:59:22 UTC  CROP  P11 P11_c01.jpg scan_box=253,1068,426,1173 size=700x425
2026-12-02 07:59:22 UTC  CROP  P12 P12_c01.jpg scan_box=883,1092,1164,1198 size=700x264
2026-12-02 07:59:22 UTC  CROP  P12 P12_c02.jpg scan_box=615,1173,1328,1295 size=700x120
2026-12-02 07:59:22 UTC  CROP  P13 P13_c01.jpg scan_box=574,1378,1250,1481 size=700x107
2026-12-02 07:59:22 UTC  CROP  P13 P13_c02.jpg scan_box=704,1484,1484,1575 size=700x82
2026-12-02 07:59:23 UTC  CROP  P13 P13_c03.jpg scan_box=574,1630,1232,1801 size=700x182
2026-12-02 07:59:23 UTC  CROP  P13 P13_c04.jpg scan_box=1200,1624,1673,1792 size=700x249
2026-12-02 07:59:23 UTC  CROP  P14 P14_c01.jpg scan_box=345,2057,701,2176 size=700x234
2026-12-02 07:59:23 UTC  CROP  P15 P15_c01.jpg scan_box=416,2131,894,2247 size=700x170
2026-12-02 07:59:23 UTC  CROP  P16 P16_c01.jpg scan_box=402,2201,916,2320 size=700x162
2026-12-02 07:59:23 UTC  CROP  P17 P17_c01.jpg scan_box=29,1693,440,2026 size=700x567
2026-12-02 07:59:23 UTC  CROP  P17 P17_c02.jpg scan_box=95,1933,367,2171 size=700x612
2026-12-02 08:00:42 UTC  CROP  P12 P12_c03.jpg scan_box=993,1175,1163,1281 size=700x436
2026-12-02 08:00:42 UTC  CROP  P16 P16_c02.jpg scan_box=917,2164,1277,2275 size=700x216
2026-12-02 08:01:39 UTC  READINGS  places=16 letters=32 seen_sha256=babca83e85f24add7c406079385f17e1d2d6be9db2f58ff31657ba43ac4854ec
2026-12-02 08:04:33 UTC  APPLY  places=16 changed=8 page_sha256=fc5267f03fa3c952bb71b60c0f893e3dc573dfc22884c2793f871720e80cc43c answers_sha256=1a0202e01abcaa0f6e4d66d040e5ab5c4417e7f9058df04a1fbce1138224ed0c unknown_commands=0
2026-12-02 08:04:34 UTC  DONE  all conditions hold
2026-12-02 08:24:20 UTC  DONE  all conditions hold
2026-12-02 08:31:07 UTC  DONE  all conditions hold
2026-12-02 08:32:21 UTC  DONE  all conditions hold
```
