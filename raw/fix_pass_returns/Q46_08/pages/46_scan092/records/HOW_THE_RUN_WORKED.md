# How the run worked: Q46_08_46_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_08_46_092

Page: cote 46, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:51 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=21
2026-12-03 15:11:36 UTC  CROP  P02 P02_c01.jpg scan_box=742,300,1045,370 size=700x162
2026-12-03 15:11:36 UTC  CROP  P03 P03_c01.jpg scan_box=594,455,887,531 size=700x182
2026-12-03 15:11:36 UTC  CROP  P04 P04_c01.jpg scan_box=763,518,888,594 size=700x426
2026-12-03 15:11:37 UTC  CROP  P05 P05_c01.jpg scan_box=703,617,870,684 size=700x281
2026-12-03 15:11:37 UTC  CROP  P06 P06_c01.jpg scan_box=1100,710,1220,799 size=700x519
2026-12-03 15:11:37 UTC  CROP  P08 P08_c01.jpg scan_box=853,893,1117,965 size=700x191 on=G03
2026-12-03 15:11:37 UTC  CROP  P11 P11_c01.jpg scan_box=852,984,1072,1053 size=700x220
2026-12-03 15:11:38 UTC  CROP  P13 P13_c01.jpg scan_box=765,1191,1053,1280 size=700x216
2026-12-03 15:11:38 UTC  CROP  P14 P14_c01.jpg scan_box=424,1257,638,1320 size=700x206
2026-12-03 15:11:38 UTC  CROP  P15 P15_c01.jpg scan_box=424,1302,611,1372 size=700x262
2026-12-03 15:11:38 UTC  CROP  P16 P16_c01.jpg scan_box=659,1298,1089,1384 size=700x140
2026-12-03 15:11:38 UTC  CROP  P17 P17_c01.jpg scan_box=1150,1283,1564,1372 size=700x150
2026-12-03 15:11:39 UTC  CROP  P18 P18_c01.jpg scan_box=897,1385,1262,1468 size=700x159
2026-12-03 15:11:39 UTC  CROP  P19 P19_c01.jpg scan_box=850,1472,1257,1547 size=700x129
2026-12-03 15:11:39 UTC  CROP  P20 P20_c01.jpg scan_box=940,1526,1198,1617 size=700x247
2026-12-03 15:11:40 UTC  CROP  P20 P20_c02.jpg scan_box=491,1914,1027,2025 size=700x145
2026-12-03 15:11:40 UTC  CROP  P21 P21_c01.jpg scan_box=1125,2018,1652,2139 size=700x161
2026-12-03 15:11:40 UTC  CROP  P22 P22_c01.jpg scan_box=15,15,286,664 size=292x700
2026-12-03 15:11:40 UTC  CROP  P22 P22_c02.jpg scan_box=15,621,286,1285 size=286x700
2026-12-03 15:11:41 UTC  CROP  P22 P22_c03.jpg scan_box=15,1247,290,1983 size=262x700
2026-12-03 15:12:55 UTC  CROP  P22 P22_c04.jpg scan_box=240,1312,393,1964 size=164x700
2026-12-03 15:14:05 UTC  READINGS  places=17 letters=32 seen_sha256=3ec0099c378205033d25376158a004c32065da9fc74c721ad907c5ca033c8004
2026-12-03 15:18:14 UTC  APPLY  places=17 changed=10 page_sha256=c8dc2663dfc0a764d7b10cdfdc767bbfb3cb3a8d006c134803c1c970381b3811 answers_sha256=4e55a306f001405feca0ebcd50bfd7875e92ab141fcfe7d07a45fc5f7cae23ae unknown_commands=0
2026-12-03 15:18:14 UTC  DONE  all conditions hold
2026-12-03 15:37:03 UTC  DONE  all conditions hold
```
