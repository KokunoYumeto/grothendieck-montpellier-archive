# How the run worked: Q156x6_07_156-6_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_07_156-6_064

Page: cote 156-6, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 11:52:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:23 UTC  PLACES  places=21 pictures=6 his=3 placed_by_map=20
2026-12-03 11:46:55 UTC  CROP  P01 P01_c01.jpg scan_box=555,198,658,284 size=700x584
2026-12-03 11:46:55 UTC  CROP  P02 P02_c01.jpg scan_box=719,185,843,274 size=700x502
2026-12-03 11:46:56 UTC  CROP  P03 P03_c01.jpg scan_box=315,513,426,600 size=700x549
2026-12-03 11:46:56 UTC  CROP  P04 P04_c01.jpg scan_box=285,647,439,738 size=700x414
2026-12-03 11:46:56 UTC  CROP  P05 P05_c01.jpg scan_box=1287,605,1457,692 size=700x358
2026-12-03 11:46:56 UTC  CROP  P06 P06_c01.jpg scan_box=295,779,623,862 size=700x177
2026-12-03 11:46:56 UTC  CROP  P08 P08_c01.jpg scan_box=1013,908,1126,1026 size=670x700
2026-12-03 11:46:57 UTC  CROP  P09 P09_c01.jpg scan_box=653,1032,752,1112 size=700x566
2026-12-03 11:46:57 UTC  CROP  P09 P09_c02.jpg scan_box=817,999,902,1142 size=416x700
2026-12-03 11:46:57 UTC  CROP  P10 P10_c01.jpg scan_box=1021,1029,1206,1130 size=700x382
2026-12-03 11:46:57 UTC  CROP  P11 P11_c01.jpg scan_box=1223,1005,1364,1104 size=700x491
2026-12-03 11:46:57 UTC  CROP  P12 P12_c01.jpg scan_box=306,1178,593,1269 size=700x222
2026-12-03 11:46:57 UTC  CROP  P14 P14_c01.jpg scan_box=1199,1234,1612,1336 size=700x173
2026-12-03 11:46:58 UTC  CROP  P15 P15_c01.jpg scan_box=1426,1567,1645,1668 size=700x323
2026-12-03 11:46:58 UTC  CROP  P16 P16_c01.jpg scan_box=506,1805,813,1919 size=700x260
2026-12-03 11:46:58 UTC  CROP  P17 P17_c01.jpg scan_box=1478,1777,1561,1826 size=700x413
2026-12-03 11:46:58 UTC  CROP  P18 P18_c01.jpg scan_box=314,1982,677,2103 size=700x233
2026-12-03 11:46:58 UTC  CROP  P18 P18_c02.jpg scan_box=559,1977,676,2058 size=700x485
2026-12-03 11:46:59 UTC  CROP  P19 P19_c01.jpg scan_box=537,2058,787,2163 size=700x294
2026-12-03 11:46:59 UTC  CROP  P20 P20_c01.jpg scan_box=733,2085,1203,2184 size=700x147
2026-12-03 11:46:59 UTC  CROP  P20 P20_c02.jpg scan_box=723,2158,1217,2311 size=700x217
2026-12-03 11:46:59 UTC  CROP  P21 P21_c01.jpg scan_box=122,2149,258,2251 size=700x525
2026-12-03 11:46:59 UTC  CROP  P22 P22_c01.jpg scan_box=28,2249,689,2347 size=700x104 on=G05
2026-12-03 11:46:59 UTC  CROP  P22 P22_c02.jpg scan_box=531,2300,627,2347 size=700x343 on=G05
2026-12-03 11:47:54 UTC  CROP  P20 P20_c03.jpg scan_box=1157,2141,1669,2312 size=700x234
2026-12-03 11:49:04 UTC  READINGS  places=21 letters=42 seen_sha256=e1899c6d072da07b5718921c1f87ee810b052eeaf19fed25f8ed58864cd59d5a
2026-12-03 11:51:06 UTC  CROP  P20 P20_c04.jpg scan_box=1228,2061,1622,2155 size=700x167
2026-12-03 11:51:06 UTC  CROP  X01 X01_c01.jpg scan_box=894,393,1027,503 size=700x579 on=G02
2026-12-03 11:51:06 UTC  CROP  X02 X02_c01.jpg scan_box=1061,1950,1209,2058 size=700x511 on=G04
2026-12-03 11:52:52 UTC  APPLY  places=21 changed=13 page_sha256=1e1c5f404b35116968f62abd5cc61ee27ef969c98703d4511e24b5010c3c1b47 answers_sha256=25824e73fd8267051cc7bf360449065556eaf2023b5e8e4c451203d98f585c86 unknown_commands=0
2026-12-03 11:52:53 UTC  DONE  all conditions hold
```
