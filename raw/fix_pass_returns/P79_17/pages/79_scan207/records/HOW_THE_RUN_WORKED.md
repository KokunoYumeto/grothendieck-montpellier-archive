# How the run worked: P79_17_79_207

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_17_79_207

Page: cote 79, scan 207. Written by tools/done.py from out/progress.log, 2026-12-02 08:45:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 8 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:20 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=29
2026-12-02 08:33:34 UTC  CROP  P01 P01_c01.jpg scan_box=735,96,950,166 size=700x228
2026-12-02 08:33:34 UTC  CROP  P02 P02_c01.jpg scan_box=442,245,629,334 size=700x333
2026-12-02 08:33:34 UTC  CROP  P02 P02_c02.jpg scan_box=666,201,893,287 size=700x265
2026-12-02 08:33:35 UTC  CROP  P03 P03_c01.jpg scan_box=1098,197,1215,267 size=700x419
2026-12-02 08:33:35 UTC  CROP  P04 P04_c01.jpg scan_box=1213,199,1421,281 size=700x276
2026-12-02 08:33:35 UTC  CROP  P05 P05_c01.jpg scan_box=544,281,897,375 size=700x186
2026-12-02 08:33:35 UTC  CROP  P06 P06_c01.jpg scan_box=1096,348,1260,424 size=700x324
2026-12-02 08:33:35 UTC  CROP  P07 P07_c01.jpg scan_box=783,499,951,575 size=700x317
2026-12-02 08:33:36 UTC  CROP  P08 P08_c01.jpg scan_box=334,583,796,678 size=700x144
2026-12-02 08:33:36 UTC  CROP  P09 P09_c01.jpg scan_box=813,630,1062,716 size=700x242
2026-12-02 08:33:36 UTC  CROP  P10 P10_c01.jpg scan_box=1475,651,1562,724 size=700x587
2026-12-02 08:33:36 UTC  CROP  P11 P11_c01.jpg scan_box=471,804,772,940 size=700x316
2026-12-02 08:33:36 UTC  CROP  P11 P11_c02.jpg scan_box=1316,728,1668,832 size=700x207
2026-12-02 08:33:36 UTC  CROP  P12 P12_c01.jpg scan_box=829,883,1146,1006 size=700x272
2026-12-02 08:33:37 UTC  CROP  P14 P14_c01.jpg scan_box=639,982,1195,1091 size=700x137
2026-12-02 08:33:37 UTC  CROP  P15 P15_c01.jpg scan_box=314,1218,664,1340 size=700x244
2026-12-02 08:33:37 UTC  CROP  P16 P16_c01.jpg scan_box=701,1187,1000,1301 size=700x267
2026-12-02 08:33:37 UTC  CROP  P17 P17_c01.jpg scan_box=1191,1226,1468,1345 size=700x301
2026-12-02 08:33:37 UTC  CROP  P18 P18_c01.jpg scan_box=559,1493,839,1579 size=700x215
2026-12-02 08:33:38 UTC  CROP  P19 P19_c01.jpg scan_box=715,1557,1047,1657 size=700x211
2026-12-02 08:33:38 UTC  CROP  P20 P20_c01.jpg scan_box=1082,1630,1175,1712 size=700x617
2026-12-02 08:33:38 UTC  CROP  P21 P21_c01.jpg scan_box=1171,1621,1365,1718 size=700x350
2026-12-02 08:33:38 UTC  CROP  P23 P23_c01.jpg scan_box=315,1913,462,2003 size=700x429
2026-12-02 08:33:38 UTC  CROP  P24 P24_c01.jpg scan_box=488,1973,735,2079 size=700x300
2026-12-02 08:33:38 UTC  CROP  P24 P24_c02.jpg scan_box=727,1910,1135,2039 size=700x221
2026-12-02 08:33:39 UTC  CROP  P25 P25_c01.jpg scan_box=969,2010,1082,2101 size=700x564
2026-12-02 08:33:39 UTC  CROP  P27 P27_c01.jpg scan_box=722,2070,991,2154 size=700x219
2026-12-02 08:33:39 UTC  CROP  P28 P28_c01.jpg scan_box=1274,2087,1540,2168 size=700x213
2026-12-02 08:33:40 UTC  CROP  P29 P29_c01.jpg scan_box=570,2212,1254,2319 size=700x110
2026-12-02 08:33:40 UTC  CROP  P29 P29_c02.jpg scan_box=1268,2158,1657,2284 size=700x227
2026-12-02 08:33:40 UTC  CROP  P30 P30_c01.jpg scan_box=194,871,455,1037 size=700x445 on=G02
2026-12-02 08:35:33 UTC  READINGS  places=27 letters=54 seen_sha256=8f2f70bbc5c200a3bcff20e29d428a6ef7939be4b77c1159ebeec1559384a37c
2026-12-02 08:36:45 UTC  CROP  P14 P14_c02.jpg scan_box=923,985,1214,1067 size=700x197
2026-12-02 08:36:45 UTC  CROP  P29 P29_c03.jpg scan_box=1001,2180,1224,2268 size=700x276
2026-12-02 08:41:12 UTC  APPLY  places=27 changed=10 page_sha256=be12ef557dad0fbb787e748af0091a32b5094ede508ffe82d5f7866e57378f0a answers_sha256=06b77b64e844aea6512136f8cd87ba745fc8f851c22380a47723b375ae1f7c31 unknown_commands=1
2026-12-02 08:41:12 UTC  DONE  all conditions hold
2026-12-02 08:42:50 UTC  APPLY  places=27 changed=10 page_sha256=ac325df11659770e75034ff00197c763e4005323aa8010cab1de015e24a8ac58 answers_sha256=e065bc29765c3a2486348d2692b987fb1c666f73a79c2d8a1a0a0ad7c0437079 unknown_commands=0
2026-12-02 08:42:50 UTC  DONE  all conditions hold
2026-12-02 08:43:50 UTC  APPLY  places=27 changed=10 page_sha256=ac325df11659770e75034ff00197c763e4005323aa8010cab1de015e24a8ac58 answers_sha256=803a35eeab1b659e1044fdc9e5acbafeced8632edfaaa5fc03e9a8d7ecf9dee0 unknown_commands=0
2026-12-02 08:43:50 UTC  DONE  all conditions hold
2026-12-02 08:45:14 UTC  DONE  all conditions hold
```
