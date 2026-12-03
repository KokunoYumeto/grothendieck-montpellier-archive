# How the run worked: Q157x1_36_157-1_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_36_157-1_185

Page: cote 157-1, scan 185. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:21 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=39
2026-12-03 15:48:02 UTC  CROP  P02 P02_c01.jpg scan_box=452,195,699,280 size=700x241 on=G01
2026-12-03 15:48:02 UTC  CROP  P04 P04_c01.jpg scan_box=850,178,1320,282 size=700x155 on=G01
2026-12-03 15:48:02 UTC  CROP  P04 P04_c02.jpg scan_box=1297,153,1643,274 size=700x245 on=G01
2026-12-03 15:48:02 UTC  CROP  P05 P05_c01.jpg scan_box=629,252,870,327 size=700x218 on=G01
2026-12-03 15:48:03 UTC  CROP  P13 P13_c01.jpg scan_box=1534,488,1657,587 size=700x563 on=G02
2026-12-03 15:48:03 UTC  CROP  P14 P14_c01.jpg scan_box=144,815,750,937 size=700x141 on=G02
2026-12-03 15:48:03 UTC  CROP  P14 P14_c02.jpg scan_box=1060,754,1608,855 size=700x129 on=G02
2026-12-03 15:48:03 UTC  CROP  P15 P15_c01.jpg scan_box=1329,626,1561,752 size=700x380 on=G02
2026-12-03 15:48:03 UTC  CROP  P18 P18_c01.jpg scan_box=1155,833,1337,917 size=700x323 on=G02
2026-12-03 15:48:04 UTC  CROP  P22 P22_c01.jpg scan_box=1257,1069,1548,1174 size=700x253 on=G03
2026-12-03 15:48:04 UTC  CROP  P24 P24_c01.jpg scan_box=194,1363,597,1515 size=700x264 on=G03
2026-12-03 15:48:04 UTC  CROP  P25 P25_c01.jpg scan_box=1234,1214,1669,1342 size=700x206 on=G03
2026-12-03 15:48:04 UTC  CROP  P26 P26_c01.jpg scan_box=194,1530,678,1669 size=700x201 on=G03
2026-12-03 15:48:05 UTC  CROP  P34 P34_c01.jpg scan_box=793,1826,1367,1947 size=700x148 on=G04
2026-12-03 15:48:05 UTC  CROP  P35 P35_c01.jpg scan_box=249,1925,944,2062 size=700x138 on=G04
2026-12-03 15:48:05 UTC  CROP  P37 P37_c01.jpg scan_box=736,2163,1036,2254 size=700x212 on=G04
2026-12-03 15:50:39 UTC  CROP  P34 P34_c02.jpg scan_box=881,1864,982,1943 size=700x548 on=G04
2026-12-03 15:51:14 UTC  READINGS  places=14 letters=14 seen_sha256=b0bbd4a5b7e0bc76fd06513ff956a752cdae313bdf80c40ff999e82e629d9303
2026-12-03 15:52:18 UTC  CROP  P07 P07_c01.jpg scan_box=617,328,725,418 size=700x583 on=G01
2026-12-03 15:52:18 UTC  CROP  X01 X01_c01.jpg scan_box=242,2076,544,2159 size=700x192 on=G04
2026-12-03 15:57:24 UTC  APPLY  places=14 changed=7 page_sha256=8e3280c4f88cf6f8a6c85fe21318b85457161c1b1315e8e28b756546bb336d54 answers_sha256=0960b53191ac28edeeb69c126b1341ab734c69d417a4257fabe37c38b8d746be unknown_commands=0
2026-12-03 15:57:24 UTC  DONE  all conditions hold
2026-12-03 15:58:28 UTC  DONE  all conditions hold
2026-12-03 15:59:54 UTC  DONE  all conditions hold
```
