# How the run worked: Q156x7_13_156-7_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_13_156-7_070

Page: cote 156-7, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 11:52:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G04 x0.75)).

## The log

```
2026-12-03 11:44:40 UTC  PLACES  places=25 pictures=7 his=4 placed_by_map=27
2026-12-03 11:45:56 UTC  CROP  P01 P01_c01.jpg scan_box=284,42,391,132 size=700x589
2026-12-03 11:45:57 UTC  CROP  P02 P02_c01.jpg scan_box=925,273,1301,373 size=700x186
2026-12-03 11:45:57 UTC  CROP  P04 P04_c01.jpg scan_box=1338,512,1591,596 size=700x232
2026-12-03 11:45:57 UTC  CROP  P06 P06_c01.jpg scan_box=642,899,1308,979 size=700x84
2026-12-03 11:45:57 UTC  CROP  P08 P08_c01.jpg scan_box=333,1097,689,1171 size=700x146
2026-12-03 11:45:57 UTC  CROP  P10 P10_c01.jpg scan_box=728,1168,804,1242 size=700x682
2026-12-03 11:45:57 UTC  CROP  P11 P11_c01.jpg scan_box=793,1168,1038,1246 size=700x223
2026-12-03 11:45:58 UTC  CROP  P12 P12_c01.jpg scan_box=777,1221,1145,1302 size=700x154
2026-12-03 11:45:58 UTC  CROP  P13 P13_c01.jpg scan_box=1242,1307,1633,1413 size=700x190
2026-12-03 11:45:58 UTC  CROP  P14 P14_c01.jpg scan_box=305,1449,665,1520 size=700x138
2026-12-03 11:45:58 UTC  CROP  P18 P18_c01.jpg scan_box=587,1772,1048,1862 size=700x137
2026-12-03 11:45:58 UTC  CROP  P19 P19_c01.jpg scan_box=1123,1721,1616,1832 size=700x158
2026-12-03 11:45:59 UTC  CROP  P20 P20_c01.jpg scan_box=321,1959,481,2035 size=700x332
2026-12-03 11:45:59 UTC  CROP  P21 P21_c01.jpg scan_box=1251,2059,1536,2124 size=700x160
2026-12-03 11:45:59 UTC  CROP  P22 P22_c01.jpg scan_box=1215,2094,1324,2170 size=700x488
2026-12-03 11:45:59 UTC  CROP  P23 P23_c01.jpg scan_box=662,2203,864,2255 size=700x180
2026-12-03 11:45:59 UTC  CROP  P24 P24_c01.jpg scan_box=1221,1880,1276,1936 size=688x700
2026-12-03 11:46:00 UTC  CROP  P25 P25_c01.jpg scan_box=1239,2251,1435,2285 size=700x121
2026-12-03 11:46:00 UTC  CROP  P26 P26_c01.jpg scan_box=1450,2243,1663,2296 size=700x174
2026-12-03 11:46:00 UTC  CROP  P27 P27_c01.jpg scan_box=483,2293,1211,2334 size=700x39
2026-12-03 11:46:00 UTC  CROP  P28 P28_c01.jpg scan_box=31,2033,426,2150 size=700x207
2026-12-03 11:46:00 UTC  CROP  P29 P29_c01.jpg scan_box=31,2133,450,2253 size=700x200
2026-12-03 11:46:01 UTC  CROP  P30 P30_c01.jpg scan_box=617,23,777,132 size=700x477
2026-12-03 11:46:53 UTC  CROP  P12 P12_c02.jpg scan_box=1170,1089,1641,1342 size=700x376
2026-12-03 11:46:54 UTC  CROP  P19 P19_c02.jpg scan_box=815,1828,1621,1905 size=700x67
2026-12-03 11:46:54 UTC  CROP  P20 P20_c02.jpg scan_box=1242,1883,1634,2051 size=700x300
2026-12-03 11:46:55 UTC  CROP  P22 P22_c02.jpg scan_box=1025,2129,1163,2207 size=700x396 on=G07
2026-12-03 11:46:55 UTC  CROP  P24 P24_c02.jpg scan_box=7,2081,315,2237 size=700x355 on=page.jpg
2026-12-03 11:46:55 UTC  CROP  P27 P27_c02.jpg scan_box=532,2299,808,2334 size=700x89
2026-12-03 11:46:55 UTC  CROP  P03 P03_c01.jpg scan_box=461,573,577,634 size=700x368
2026-12-03 11:48:18 UTC  READINGS  places=25 letters=46 seen_sha256=febf6a14bdd142e945e92a476feeb9cf3993e8404a4ee6d139a5527aae93da83
2026-12-03 11:52:05 UTC  APPLY  places=25 changed=12 page_sha256=dc92a75aa53763807fb12bc072306c8b16b9f55936a92eaadb7f7586ba45c475 answers_sha256=21d0748f29606db8d17a1debdbf0e209e3d0729623ec2afd87de74f6c714df3c unknown_commands=0
2026-12-03 11:52:05 UTC  DONE  all conditions hold
```
