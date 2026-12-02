# How the run worked: Q14_08_14_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_08_14_015

Page: cote 14, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:26 UTC  PLACES  places=24 pictures=3 his=0 placed_by_map=30
2026-12-02 09:30:42 UTC  CROP  P01 P01_c01.jpg scan_box=1271,56,1515,123 size=700x192
2026-12-02 09:30:42 UTC  CROP  P02 P02_c01.jpg scan_box=257,188,542,275 size=700x214
2026-12-02 09:30:42 UTC  CROP  P02 P02_c02.jpg scan_box=1029,150,1597,225 size=700x92
2026-12-02 09:30:43 UTC  CROP  P03 P03_c01.jpg scan_box=871,224,1340,275 size=700x76
2026-12-02 09:30:43 UTC  CROP  P04 P04_c01.jpg scan_box=977,260,1087,318 size=700x369
2026-12-02 09:30:43 UTC  CROP  P07 P07_c01.jpg scan_box=1197,485,1476,555 size=700x176
2026-12-02 09:30:43 UTC  CROP  P10 P10_c01.jpg scan_box=273,1079,511,1182 size=700x303
2026-12-02 09:30:43 UTC  CROP  P11 P11_c01.jpg scan_box=962,1042,1179,1112 size=700x226
2026-12-02 09:30:43 UTC  CROP  P12 P12_c01.jpg scan_box=477,1146,902,1271 size=700x206
2026-12-02 09:30:43 UTC  CROP  P13 P13_c01.jpg scan_box=1203,1117,1510,1211 size=700x214
2026-12-02 09:30:44 UTC  CROP  P14 P14_c01.jpg scan_box=290,1411,638,1484 size=700x147
2026-12-02 09:30:44 UTC  CROP  P15 P15_c01.jpg scan_box=878,1336,1194,1442 size=700x235
2026-12-02 09:30:44 UTC  CROP  P16 P16_c01.jpg scan_box=1263,1284,1706,1396 size=700x177
2026-12-02 09:30:44 UTC  CROP  P17 P17_c01.jpg scan_box=672,1498,858,1576 size=700x294
2026-12-02 09:30:44 UTC  CROP  P19 P19_c01.jpg scan_box=485,1598,652,1677 size=700x331
2026-12-02 09:30:44 UTC  CROP  P20 P20_c01.jpg scan_box=658,1566,745,1639 size=700x587
2026-12-02 09:30:45 UTC  CROP  P23 P23_c01.jpg scan_box=1049,1804,1237,1899 size=700x354
2026-12-02 09:30:45 UTC  CROP  P24 P24_c01.jpg scan_box=696,1945,753,2057 size=356x700
2026-12-02 09:30:45 UTC  CROP  P25 P25_c01.jpg scan_box=828,1940,1028,2024 size=700x294
2026-12-02 09:30:45 UTC  CROP  P26 P26_c01.jpg scan_box=541,2055,643,2101 size=700x316
2026-12-02 09:30:45 UTC  CROP  P27 P27_c01.jpg scan_box=877,1959,1085,2083 size=700x417
2026-12-02 09:30:45 UTC  CROP  P28 P28_c01.jpg scan_box=1097,1955,1211,2051 size=700x589
2026-12-02 09:30:46 UTC  CROP  P29 P29_c01.jpg scan_box=952,2091,1093,2152 size=700x303
2026-12-02 09:30:46 UTC  CROP  P30 P30_c01.jpg scan_box=327,2150,548,2204 size=700x171
2026-12-02 09:30:46 UTC  CROP  P31 P31_c01.jpg scan_box=111,934,424,1078 size=700x322 on=G02
2026-12-02 09:32:36 UTC  READINGS  places=24 letters=46 seen_sha256=7f5a6f8d555e34496a08adf1e21261ed45faaa32a37fc7227a2f0119211700a6
2026-12-02 09:34:38 UTC  CROP  P02 P02_c03.jpg scan_box=660,173,952,245 size=700x173
2026-12-02 09:34:38 UTC  CROP  P30 P30_c02.jpg scan_box=392,2152,538,2208 size=700x268
2026-12-02 09:34:38 UTC  CROP  P31 P31_c02.jpg scan_box=336,904,427,980 size=700x585 on=G02
2026-12-02 09:36:30 UTC  APPLY  places=24 changed=11 page_sha256=0302daa3aaa011a3705dbb7af595fb3c19042528f375175949b9f1a9c2285708 answers_sha256=dd1fd7b1d1788dcb5e93eff19bee1a26a34c72b85603914e8d2bb4508c3b13f9 unknown_commands=0
2026-12-02 09:36:31 UTC  DONE  all conditions hold
2026-12-02 09:49:05 UTC  APPLY  places=24 changed=11 page_sha256=0302daa3aaa011a3705dbb7af595fb3c19042528f375175949b9f1a9c2285708 answers_sha256=3723ccd9272af7415c423ea10a181aba2e2ddf827ac694d97267bd9968ff5398 unknown_commands=0
2026-12-02 09:49:05 UTC  DONE  all conditions hold
2026-12-02 09:54:58 UTC  DONE  all conditions hold
```
