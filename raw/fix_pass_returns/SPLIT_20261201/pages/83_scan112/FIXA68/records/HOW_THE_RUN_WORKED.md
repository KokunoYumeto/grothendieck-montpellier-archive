# How the run worked: FIXA68_83_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_112

Page: cote 83, scan 112. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:51 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=12
2026-12-01 15:10:12 UTC  CROP  P01 P01_c01.jpg scan_box=537,111,631,184 size=700x544
2026-12-01 15:10:12 UTC  CROP  P07 P07_c01.jpg scan_box=1130,938,1204,1010 size=700x681
2026-12-01 15:10:12 UTC  CROP  P08 P08_c01.jpg scan_box=966,1194,1075,1310 size=658x700
2026-12-01 15:10:12 UTC  CROP  P13 P13_c01.jpg scan_box=955,1445,1231,1532 size=700x221
2026-12-01 15:10:12 UTC  CROP  P14 P14_c01.jpg scan_box=1019,1546,1228,1648 size=700x342
2026-12-01 15:10:12 UTC  CROP  P17 P17_c01.jpg scan_box=486,1733,737,1842 size=700x304
2026-12-01 15:10:12 UTC  CROP  P17 P17_c02.jpg scan_box=774,1721,1201,1908 size=700x307
2026-12-01 15:10:12 UTC  CROP  P17 P17_c03.jpg scan_box=1198,1720,1605,1830 size=700x189
2026-12-01 15:10:12 UTC  CROP  P18 P18_c01.jpg scan_box=428,2035,739,2139 size=700x234
2026-12-01 15:10:12 UTC  CROP  P18 P18_c02.jpg scan_box=732,2032,1095,2142 size=700x212
2026-12-01 15:10:12 UTC  CROP  P21 P21_c01.jpg scan_box=249,2225,344,2318 size=700x685
2026-12-01 15:10:12 UTC  CROP  P22 P22_c01.jpg scan_box=420,2225,505,2314 size=669x700
2026-12-01 15:10:12 UTC  CROP  P23 P23_c01.jpg scan_box=703,2230,797,2318 size=700x655
2026-12-01 15:10:13 UTC  CROP  P24 P24_c01.jpg scan_box=868,2221,975,2314 size=700x608
2026-12-01 15:10:13 UTC  CROP  P26 P26_c01.jpg scan_box=1172,2022,1649,2153 size=700x192 on=G03
2026-12-01 15:10:25 UTC  CROP  P14 P14_c02.jpg scan_box=470,1554,1455,1663 size=700x77
2026-12-01 15:10:25 UTC  CROP  P25 P25_c01.jpg scan_box=1283,2236,1633,2333 size=700x194
2026-12-01 15:10:25 UTC  CROP  P18 P18_c03.jpg scan_box=468,2055,753,2144 size=700x219
2026-12-01 15:10:46 UTC  READINGS  places=13 letters=20 seen_sha256=ab05fba018b20567e1937ee9e30cf61a50b3fd327f9e672c58d1c22870031ada
2026-12-01 15:11:06 UTC  CROP  P14 P14_c03.jpg scan_box=447,1577,1014,1680 size=700x127 on=G02
2026-12-01 15:11:06 UTC  CROP  P14 P14_c04.jpg scan_box=1216,1507,1481,1657 size=700x396 on=G02
2026-12-01 15:11:07 UTC  CROP  P26 P26_c02.jpg scan_box=1167,2058,1430,2121 size=700x168 on=G03
2026-12-01 15:11:47 UTC  APPLY  places=13 changed=4 page_sha256=dd85c0916209f4a5bad0ff697f7fef05ebd3808ec05bb2783db330e7ce8dffcd answers_sha256=9e02181fbc95de4fecc8a5536b96a5153d397d1e13f0d3dcfc1b07c7aa0e219a unknown_commands=0
2026-12-01 15:11:48 UTC  DONE  all conditions hold
2026-12-01 15:39:38 UTC  DONE  all conditions hold
```
