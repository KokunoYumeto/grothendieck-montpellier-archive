# How the run worked: Q84_04_84_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_04_84_072

Page: cote 84, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:16 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=16
2026-12-02 11:36:12 UTC  CROP  P01 P01_c01.jpg scan_box=305,56,613,139 size=700x189
2026-12-02 11:36:12 UTC  CROP  P02 P02_c01.jpg scan_box=579,120,793,229 size=700x357
2026-12-02 11:36:12 UTC  CROP  P03 P03_c01.jpg scan_box=545,306,1140,555 size=700x293
2026-12-02 11:36:12 UTC  CROP  P04 P04_c01.jpg scan_box=1401,410,1621,498 size=700x280
2026-12-02 11:36:13 UTC  CROP  P07 P07_c01.jpg scan_box=191,1079,575,1153 size=700x135
2026-12-02 11:36:13 UTC  CROP  P07 P07_c02.jpg scan_box=177,1164,596,1261 size=700x162
2026-12-02 11:36:13 UTC  CROP  P09 P09_c01.jpg scan_box=435,1503,946,1640 size=700x188
2026-12-02 11:36:13 UTC  CROP  P10 P10_c01.jpg scan_box=394,1655,1030,1826 size=700x188
2026-12-02 11:36:13 UTC  CROP  P10 P10_c02.jpg scan_box=1018,1647,1547,1814 size=700x221
2026-12-02 11:36:14 UTC  CROP  P10 P10_c03.jpg scan_box=1028,1795,1662,1975 size=700x199
2026-12-02 11:36:14 UTC  CROP  P11 P11_c01.jpg scan_box=870,2046,1665,2207 size=700x142
2026-12-02 11:36:14 UTC  CROP  P12 P12_c01.jpg scan_box=702,2216,865,2283 size=700x288
2026-12-02 11:36:14 UTC  CROP  P13 P13_c01.jpg scan_box=1384,2183,1515,2257 size=700x395
2026-12-02 11:36:15 UTC  CROP  P17 P17_c01.jpg scan_box=52,1833,491,2112 size=700x445 on=G04
2026-12-02 11:36:15 UTC  CROP  P18 P18_c01.jpg scan_box=35,2129,597,2348 size=700x273 on=G04
2026-12-02 11:36:16 UTC  CROP  P19 P19_c01.jpg scan_box=473,1846,1047,2076 size=700x280 on=G04
2026-12-02 11:36:16 UTC  CROP  P20 P20_c01.jpg scan_box=1383,1912,1661,2044 size=700x332 on=G04
2026-12-02 11:37:14 UTC  CROP  P02 P02_c02.jpg scan_box=954,109,1237,240 size=700x324
2026-12-02 11:37:14 UTC  CROP  P13 P13_c02.jpg scan_box=1333,2183,1402,2253 size=690x700
2026-12-02 11:37:14 UTC  CROP  P11 P11_c02.jpg scan_box=474,2036,1020,2150 size=700x146
2026-12-02 11:38:48 UTC  READINGS  places=14 letters=27 seen_sha256=2453f49dd3644aee719f4c150e16d602ecf8ecd43326731a5b9ba477a36b78f5
2026-12-02 11:39:47 UTC  CROP  P11 P11_c03.jpg scan_box=1260,2100,1344,2158 size=700x483
2026-12-02 11:42:34 UTC  APPLY  places=14 changed=7 page_sha256=588c9308148040455f0e164c9e3e97e04faa4f729bd0cbf540cd0d2c55e7b2b4 answers_sha256=4d2b87dccccdbca61712e359c5be19fbbd5e00a8287831d8ccf3b1fb054cfec6 unknown_commands=1
2026-12-02 11:42:34 UTC  DONE  all conditions hold
2026-12-02 11:43:26 UTC  APPLY  places=14 changed=7 page_sha256=5b6666d1e9648eec5db16f662b0c4014b4c23a3b8f4a10390053c64e14753212 answers_sha256=6d86df08cec804eacb8695825380a4b5a0425d519bfdd5c901b866a5cf5a0487 unknown_commands=0
2026-12-02 11:43:26 UTC  DONE  all conditions hold
2026-12-02 12:13:46 UTC  DONE  all conditions hold
```
