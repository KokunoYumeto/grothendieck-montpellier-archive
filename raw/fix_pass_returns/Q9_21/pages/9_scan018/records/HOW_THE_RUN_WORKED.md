# How the run worked: Q9_21_9_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_21_9_018

Page: cote 9, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 08:52:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:30:11 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=21
2026-12-03 08:30:56 UTC  CROP  P01 P01_c01.jpg scan_box=658,67,732,143 size=682x700
2026-12-03 08:30:56 UTC  CROP  P03 P03_c01.jpg scan_box=228,225,509,317 size=700x229
2026-12-03 08:30:57 UTC  CROP  P06 P06_c01.jpg scan_box=572,850,709,924 size=700x378
2026-12-03 08:30:57 UTC  CROP  P07 P07_c01.jpg scan_box=740,836,1242,936 size=700x139
2026-12-03 08:30:57 UTC  CROP  P08 P08_c01.jpg scan_box=1035,941,1304,1038 size=700x252
2026-12-03 08:30:57 UTC  CROP  P09 P09_c01.jpg scan_box=1413,952,1678,1050 size=700x259
2026-12-03 08:30:57 UTC  CROP  P10 P10_c01.jpg scan_box=678,1014,914,1141 size=700x377
2026-12-03 08:30:57 UTC  CROP  P13 P13_c01.jpg scan_box=983,1241,1198,1338 size=700x316
2026-12-03 08:30:58 UTC  CROP  P15 P15_c01.jpg scan_box=1221,1519,1593,1591 size=700x135
2026-12-03 08:30:58 UTC  CROP  P16 P16_c01.jpg scan_box=1320,1564,1497,1631 size=700x265
2026-12-03 08:30:58 UTC  CROP  P17 P17_c01.jpg scan_box=240,1807,780,1900 size=700x121
2026-12-03 08:30:58 UTC  CROP  P18 P18_c01.jpg scan_box=979,1739,1300,1843 size=700x227
2026-12-03 08:30:58 UTC  CROP  P20 P20_c01.jpg scan_box=803,1941,1060,2041 size=700x272
2026-12-03 08:30:59 UTC  CROP  P21 P21_c01.jpg scan_box=1455,2063,1692,2157 size=700x278
2026-12-03 08:30:59 UTC  CROP  P22 P22_c01.jpg scan_box=48,1519,249,1652 size=700x463 on=G05
2026-12-03 08:31:46 UTC  READINGS  places=16 letters=32 seen_sha256=1e94c9dc37743a899190eef4cab673157c62a839b5c40598884a3e39cc224f48
2026-12-03 08:32:47 UTC  CROP  P21 P21_c02.jpg scan_box=242,2183,591,2254 size=700x142
2026-12-03 08:32:47 UTC  CROP  P10 P10_c02.jpg scan_box=757,1063,1108,1141 size=700x156
2026-12-03 08:32:47 UTC  CROP  P02 P02_c01.jpg scan_box=816,63,937,130 size=700x388
2026-12-03 08:33:59 UTC  APPLY  places=16 changed=0 page_sha256=d6e073b47058b6619f5a9bb0ba8438a0095437bdabf91402b716d0904a62fa0e answers_sha256=abdf195d4eeb1c3b8d213d67fe200c4f9fa53f2260a0f791c923123750bd952a unknown_commands=0
2026-12-03 08:33:59 UTC  DONE  all conditions hold
2026-12-03 08:52:02 UTC  DONE  all conditions hold
```
