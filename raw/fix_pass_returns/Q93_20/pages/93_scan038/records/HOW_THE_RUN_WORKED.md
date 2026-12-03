# How the run worked: Q93_20_93_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_20_93_038

Page: cote 93, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 08:58:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:47:24 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=30
2026-12-03 08:50:07 UTC  CROP  P03 P03_c01.jpg scan_box=580,250,648,318 size=700x700
2026-12-03 08:50:07 UTC  CROP  P03 P03_c02.jpg scan_box=737,244,952,314 size=700x228
2026-12-03 08:50:07 UTC  CROP  P04 P04_c01.jpg scan_box=1188,386,1306,454 size=700x403
2026-12-03 08:50:08 UTC  CROP  P06 P06_c01.jpg scan_box=808,530,969,597 size=700x291
2026-12-03 08:50:08 UTC  CROP  P08 P08_c01.jpg scan_box=744,672,975,753 size=700x245
2026-12-03 08:50:08 UTC  CROP  P10 P10_c01.jpg scan_box=1293,751,1675,810 size=700x108
2026-12-03 08:50:08 UTC  CROP  P12 P12_c01.jpg scan_box=1112,808,1183,880 size=690x700
2026-12-03 08:50:08 UTC  CROP  P12 P12_c02.jpg scan_box=1184,817,1407,893 size=700x239
2026-12-03 08:50:08 UTC  CROP  P13 P13_c01.jpg scan_box=378,895,510,952 size=700x302
2026-12-03 08:50:08 UTC  CROP  P16 P16_c01.jpg scan_box=1447,889,1523,958 size=700x636
2026-12-03 08:50:09 UTC  CROP  P20 P20_c01.jpg scan_box=393,1022,520,1098 size=700x419
2026-12-03 08:50:09 UTC  CROP  P23 P23_c01.jpg scan_box=585,1089,816,1170 size=700x245
2026-12-03 08:50:09 UTC  CROP  P23 P23_c02.jpg scan_box=811,1068,1029,1203 size=700x433
2026-12-03 08:50:09 UTC  CROP  P24 P24_c01.jpg scan_box=665,1244,941,1316 size=700x183
2026-12-03 08:50:09 UTC  CROP  P24 P24_c02.jpg scan_box=984,1240,1298,1311 size=700x158
2026-12-03 08:50:10 UTC  CROP  P27 P27_c01.jpg scan_box=727,1449,957,1529 size=700x243
2026-12-03 08:50:10 UTC  CROP  P28 P28_c01.jpg scan_box=1555,1529,1704,1595 size=700x310
2026-12-03 08:50:10 UTC  CROP  P31 P31_c01.jpg scan_box=11,7,253,287 size=605x700 on=page.jpg
2026-12-03 08:50:10 UTC  CROP  P32 P32_c01.jpg scan_box=74,260,197,372 size=700x637 on=page.jpg
2026-12-03 08:50:10 UTC  CROP  P14 P14_c01.jpg scan_box=837,890,907,957 size=700x670 on=G03
2026-12-03 08:52:00 UTC  CROP  P08 P08_c02.jpg scan_box=1173,682,1250,753 size=700x645
2026-12-03 08:52:00 UTC  CROP  P01 P01_c01.jpg scan_box=1312,12,1389,110 size=550x700 on=G01
2026-12-03 08:52:00 UTC  CROP  P27 P27_c02.jpg scan_box=936,1447,1210,1532 size=700x217
2026-12-03 08:52:01 UTC  READINGS  places=15 letters=28 seen_sha256=999da39bff796a10b5cb15b9d60c326c9bc608866e0db2d21be87d30b189adce
2026-12-03 08:57:13 UTC  APPLY  places=15 changed=9 page_sha256=cfb1f95999bee060727aa84d760bf3f3b033926dea0140ccd947b566ebec3ee4 answers_sha256=db5b490cc19d36c31958e82f032f372341cdbeabf8b24415478b19c09c0a744f unknown_commands=1
2026-12-03 08:57:14 UTC  DONE  all conditions hold
2026-12-03 08:58:37 UTC  DONE  all conditions hold
```
