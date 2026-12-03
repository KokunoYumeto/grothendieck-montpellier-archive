# How the run worked: Q156x7_17_156-7_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_17_156-7_092

Page: cote 156-7, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 14:31:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:24:13 UTC  PLACES  places=18 pictures=4 his=2 placed_by_map=27
2026-12-03 14:25:02 UTC  CROP  P01 P01_c01.jpg scan_box=619,130,828,264 size=700x449
2026-12-03 14:25:02 UTC  CROP  P02 P02_c01.jpg scan_box=1375,125,1597,221 size=700x303
2026-12-03 14:25:02 UTC  CROP  P08 P08_c01.jpg scan_box=1087,623,1235,714 size=700x430
2026-12-03 14:25:03 UTC  CROP  P09 P09_c01.jpg scan_box=1366,610,1464,725 size=597x700
2026-12-03 14:25:03 UTC  CROP  P10 P10_c01.jpg scan_box=946,858,1161,950 size=700x300
2026-12-03 14:25:03 UTC  CROP  P14 P14_c01.jpg scan_box=605,1391,754,1457 size=700x310
2026-12-03 14:25:03 UTC  CROP  P16 P16_c01.jpg scan_box=1048,1897,1290,1980 size=700x240
2026-12-03 14:25:03 UTC  CROP  P17 P17_c01.jpg scan_box=1319,1905,1575,1970 size=700x178
2026-12-03 14:25:03 UTC  CROP  P18 P18_c01.jpg scan_box=461,2052,705,2160 size=700x310
2026-12-03 14:25:03 UTC  CROP  P19 P19_c01.jpg scan_box=1173,2006,1536,2097 size=700x175
2026-12-03 14:25:04 UTC  CROP  P20 P20_c01.jpg scan_box=593,2092,876,2200 size=700x267
2026-12-03 14:25:04 UTC  CROP  P21 P21_c01.jpg scan_box=1186,2099,1362,2170 size=700x282
2026-12-03 14:25:04 UTC  CROP  P22 P22_c01.jpg scan_box=273,2233,392,2312 size=700x465
2026-12-03 14:25:04 UTC  CROP  P23 P23_c01.jpg scan_box=441,2217,623,2297 size=700x308
2026-12-03 14:25:04 UTC  CROP  P24 P24_c01.jpg scan_box=671,2206,949,2310 size=700x262
2026-12-03 14:25:04 UTC  CROP  P24 P24_c02.jpg scan_box=960,2188,1205,2270 size=700x234
2026-12-03 14:25:04 UTC  CROP  P25 P25_c01.jpg scan_box=1374,2182,1609,2270 size=700x262
2026-12-03 14:25:05 UTC  CROP  P26 P26_c01.jpg scan_box=876,2255,1077,2337 size=700x286
2026-12-03 14:25:05 UTC  CROP  P27 P27_c01.jpg scan_box=1497,2251,1647,2324 size=700x341
2026-12-03 14:26:40 UTC  READINGS  places=18 letters=36 seen_sha256=e83ec1fa701ac9d2488e157305a2b8635f42482993f6ab2aeed8d63f3a22d85d
2026-12-03 14:29:01 UTC  CROP  P20 P20_c02.jpg scan_box=785,2114,1170,2193 size=700x144
2026-12-03 14:29:01 UTC  CROP  X01 X01_c01.jpg scan_box=616,853,911,968 size=700x273 on=G02
2026-12-03 14:31:00 UTC  APPLY  places=18 changed=10 page_sha256=8d2d8692a4603a2d9ee85a7b68cde5d66970b806725bae460a7761ebe053fac7 answers_sha256=75bda128805a81473371fae1f40b5ca7213ac804641b11da8f9a77c8cd528b28 unknown_commands=0
2026-12-03 14:31:00 UTC  DONE  all conditions hold
```
