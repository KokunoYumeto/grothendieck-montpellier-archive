# How the run worked: Q156x8_04_156-8_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_04_156-8_024

Page: cote 156-8, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 11:57:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:50:39 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=24
2026-12-03 11:52:12 UTC  CROP  P01 P01_c01.jpg scan_box=770,55,1191,175 size=700x200
2026-12-03 11:52:13 UTC  CROP  P02 P02_c01.jpg scan_box=1045,115,1300,209 size=700x258
2026-12-03 11:52:13 UTC  CROP  P03 P03_c01.jpg scan_box=707,324,896,408 size=700x311
2026-12-03 11:52:13 UTC  CROP  P04 P04_c01.jpg scan_box=997,311,1094,414 size=659x700
2026-12-03 11:52:13 UTC  CROP  P05 P05_c01.jpg scan_box=278,425,727,532 size=700x167
2026-12-03 11:52:13 UTC  CROP  P08 P08_c01.jpg scan_box=1097,934,1309,1014 size=700x264
2026-12-03 11:52:13 UTC  CROP  P09 P09_c01.jpg scan_box=789,1021,1085,1093 size=700x170
2026-12-03 11:52:13 UTC  CROP  P10 P10_c01.jpg scan_box=282,1213,534,1291 size=700x217
2026-12-03 11:52:14 UTC  CROP  P11 P11_c01.jpg scan_box=268,1270,608,1386 size=700x239
2026-12-03 11:52:14 UTC  CROP  P12 P12_c01.jpg scan_box=956,1351,1059,1450 size=700x673
2026-12-03 11:52:14 UTC  CROP  P15 P15_c01.jpg scan_box=379,1467,766,1555 size=700x159
2026-12-03 11:52:14 UTC  CROP  P15 P15_c02.jpg scan_box=744,1429,967,1516 size=700x273
2026-12-03 11:52:14 UTC  CROP  P16 P16_c01.jpg scan_box=1193,1436,1610,1535 size=700x166
2026-12-03 11:52:14 UTC  CROP  P19 P19_c01.jpg scan_box=695,1692,923,1766 size=700x227
2026-12-03 11:52:15 UTC  CROP  P19 P19_c02.jpg scan_box=666,1816,892,1896 size=700x248
2026-12-03 11:52:15 UTC  CROP  P20 P20_c01.jpg scan_box=714,1928,851,1990 size=700x317
2026-12-03 11:52:15 UTC  CROP  P21 P21_c01.jpg scan_box=1087,2002,1211,2067 size=700x367 on=G06
2026-12-03 11:52:15 UTC  CROP  P22 P22_c01.jpg scan_box=461,2047,561,2212 size=424x700
2026-12-03 11:52:15 UTC  CROP  P22 P22_c02.jpg scan_box=1082,2027,1298,2137 size=700x356
2026-12-03 11:52:16 UTC  CROP  P22 P22_c03.jpg scan_box=1327,2016,1449,2139 size=694x700
2026-12-03 11:52:16 UTC  CROP  P22 P22_c04.jpg scan_box=1449,2002,1683,2125 size=700x368
2026-12-03 11:52:16 UTC  CROP  P25 P25_c01.jpg scan_box=250,2173,543,2254 size=700x194 on=G06
2026-12-03 11:52:16 UTC  CROP  P25 P25_c02.jpg scan_box=545,2160,764,2262 size=700x326 on=G06
2026-12-03 11:52:16 UTC  CROP  P25 P25_c03.jpg scan_box=753,2159,949,2263 size=700x371 on=G06
2026-12-03 11:53:45 UTC  READINGS  places=21 letters=41 seen_sha256=9256c18850227907d218f6f79fc60eaab6450cf0720d6c5c305c78d09fb94ed6
2026-12-03 11:55:25 UTC  CROP  X01 X01_c01.jpg scan_box=420,1978,950,2064 size=700x114 on=G06
2026-12-03 11:57:04 UTC  APPLY  places=21 changed=7 page_sha256=2bb5b2074988668a685fa41c9b4bc25245b065c912588cc8b43d6ed49c4b9edd answers_sha256=48ca7734584873d9174347c6dae19baee47f977b596d5c577974c6051e66f3c3 unknown_commands=0
2026-12-03 11:57:04 UTC  DONE  all conditions hold
2026-12-03 11:57:25 UTC  DONE  all conditions hold
```
