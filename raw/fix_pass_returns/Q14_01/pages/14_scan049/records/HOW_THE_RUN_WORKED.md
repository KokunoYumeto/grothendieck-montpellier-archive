# How the run worked: Q14_01_14_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_01_14_049

Page: cote 14, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:03:33 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-02 13:05:10 UTC  CROP  P01 P01_c01.jpg scan_box=633,152,993,250 size=700x191
2026-12-02 13:05:10 UTC  CROP  P02 P02_c01.jpg scan_box=202,271,353,338 size=700x311
2026-12-02 13:05:11 UTC  CROP  P03 P03_c01.jpg scan_box=633,271,738,325 size=700x360
2026-12-02 13:05:11 UTC  CROP  P04 P04_c01.jpg scan_box=192,317,603,431 size=700x194
2026-12-02 13:05:11 UTC  CROP  P05 P05_c01.jpg scan_box=221,403,664,537 size=700x212
2026-12-02 13:05:11 UTC  CROP  P06 P06_c01.jpg scan_box=1175,430,1642,530 size=700x150
2026-12-02 13:05:12 UTC  CROP  P07 P07_c01.jpg scan_box=558,527,681,621 size=700x535
2026-12-02 13:05:12 UTC  CROP  P09 P09_c01.jpg scan_box=1531,644,1644,721 size=700x477
2026-12-02 13:05:13 UTC  CROP  P10 P10_c01.jpg scan_box=990,935,1378,1051 size=700x209
2026-12-02 13:05:13 UTC  CROP  P11 P11_c01.jpg scan_box=1015,1079,1305,1146 size=700x162
2026-12-02 13:05:13 UTC  CROP  P12 P12_c01.jpg scan_box=222,1212,344,1283 size=700x407
2026-12-02 13:05:14 UTC  CROP  P14 P14_c01.jpg scan_box=710,1356,1255,1519 size=700x209
2026-12-02 13:05:14 UTC  CROP  P14 P14_c02.jpg scan_box=1225,1357,1675,1508 size=700x235
2026-12-02 13:05:15 UTC  CROP  P15 P15_c01.jpg scan_box=1240,1526,1579,1600 size=700x153
2026-12-02 13:05:15 UTC  CROP  P16 P16_c01.jpg scan_box=871,1620,1090,1693 size=700x233
2026-12-02 13:05:16 UTC  CROP  P17 P17_c01.jpg scan_box=1294,1856,1650,1953 size=700x191
2026-12-02 13:05:16 UTC  CROP  P18 P18_c01.jpg scan_box=1213,1970,1419,2048 size=700x265
2026-12-02 13:07:33 UTC  CROP  P17 P17_c02.jpg scan_box=1298,1851,1423,1931 size=700x448
2026-12-02 13:08:36 UTC  READINGS  places=16 letters=31 seen_sha256=8deb26181820c5ffd34723f1558553d05fea645d1afd7af98c6aaba4ab808e15
2026-12-02 13:10:05 UTC  CROP  P05 P05_c02.jpg scan_box=491,407,630,464 size=700x287
2026-12-02 13:14:34 UTC  APPLY  places=16 changed=10 page_sha256=268e6f189951a5b14363d6880cdee2449089e5c4c9403e3fc57431ba3b3d7066 answers_sha256=36d410c49ef01948abd37d3001651e9c30a606e7d6a00d92d01046869e2c47f8 unknown_commands=0
2026-12-02 13:14:34 UTC  DONE  all conditions hold
2026-12-02 13:23:21 UTC  APPLY  places=16 changed=10 page_sha256=268e6f189951a5b14363d6880cdee2449089e5c4c9403e3fc57431ba3b3d7066 answers_sha256=68523f05a15391d1dc352bcb42745e48394d064dd20c57d256b3bf6f5257fe48 unknown_commands=0
2026-12-02 13:23:21 UTC  DONE  all conditions hold
2026-12-02 13:25:02 UTC  DONE  all conditions hold
```
