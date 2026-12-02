# How the run worked: Q1_45_1_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_45_1_054

Page: cote 1, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 16 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 7 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 29 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:58 UTC  PLACES  places=35 pictures=5 his=7 placed_by_map=38
2026-12-02 08:32:38 UTC  CROP  P01 P01_c01.jpg scan_box=654,52,856,138 size=700x298
2026-12-02 08:32:38 UTC  CROP  P02 P02_c01.jpg scan_box=1131,94,1274,164 size=700x343
2026-12-02 08:32:38 UTC  CROP  P03 P03_c01.jpg scan_box=1099,163,1614,249 size=700x117
2026-12-02 08:32:38 UTC  CROP  P06 P06_c01.jpg scan_box=960,291,1148,352 size=700x227
2026-12-02 08:32:38 UTC  CROP  P07 P07_c01.jpg scan_box=403,357,680,437 size=700x202
2026-12-02 08:32:38 UTC  CROP  P08 P08_c01.jpg scan_box=1337,377,1665,461 size=700x179
2026-12-02 08:32:38 UTC  CROP  P09 P09_c01.jpg scan_box=299,456,732,518 size=700x100
2026-12-02 08:32:39 UTC  CROP  P10 P10_c01.jpg scan_box=462,566,1077,643 size=700x88
2026-12-02 08:32:39 UTC  CROP  P11 P11_c01.jpg scan_box=803,643,944,723 size=700x397
2026-12-02 08:32:39 UTC  CROP  P12 P12_c01.jpg scan_box=1108,630,1329,725 size=700x301
2026-12-02 08:32:39 UTC  CROP  P13 P13_c01.jpg scan_box=489,749,600,806 size=700x359
2026-12-02 08:32:39 UTC  CROP  P14 P14_c01.jpg scan_box=1085,731,1301,813 size=700x266
2026-12-02 08:32:39 UTC  CROP  P15 P15_c01.jpg scan_box=387,810,612,893 size=700x258
2026-12-02 08:32:40 UTC  CROP  P16 P16_c01.jpg scan_box=650,835,769,895 size=700x353
2026-12-02 08:32:40 UTC  CROP  P17 P17_c01.jpg scan_box=515,896,689,986 size=700x362
2026-12-02 08:32:40 UTC  CROP  P18 P18_c01.jpg scan_box=773,915,1070,986 size=700x167
2026-12-02 08:32:40 UTC  CROP  P19 P19_c01.jpg scan_box=506,983,781,1046 size=700x160
2026-12-02 08:32:40 UTC  CROP  P20 P20_c01.jpg scan_box=391,1060,679,1158 size=700x238
2026-12-02 08:32:40 UTC  CROP  P20 P20_c02.jpg scan_box=700,1063,931,1154 size=700x276
2026-12-02 08:32:41 UTC  CROP  P21 P21_c01.jpg scan_box=1079,1085,1283,1154 size=700x237
2026-12-02 08:32:41 UTC  CROP  P22 P22_c01.jpg scan_box=714,1166,823,1230 size=700x411
2026-12-02 08:32:41 UTC  CROP  P23 P23_c01.jpg scan_box=597,1237,851,1297 size=700x165
2026-12-02 08:32:41 UTC  CROP  P24 P24_c01.jpg scan_box=979,1233,1294,1312 size=700x176
2026-12-02 08:32:41 UTC  CROP  P25 P25_c01.jpg scan_box=654,1481,964,1557 size=700x172
2026-12-02 08:32:41 UTC  CROP  P26 P26_c01.jpg scan_box=454,1632,908,1711 size=700x122
2026-12-02 08:32:41 UTC  CROP  P27 P27_c01.jpg scan_box=1136,1624,1466,1714 size=700x191
2026-12-02 08:32:42 UTC  CROP  P28 P28_c01.jpg scan_box=1589,1665,1646,1712 size=700x577
2026-12-02 08:32:42 UTC  CROP  P29 P29_c01.jpg scan_box=1345,1739,1510,1801 size=700x263
2026-12-02 08:32:42 UTC  CROP  P30 P30_c01.jpg scan_box=448,1785,619,1855 size=700x287
2026-12-02 08:32:42 UTC  CROP  P31 P31_c01.jpg scan_box=650,1779,1256,1856 size=700x89
2026-12-02 08:32:42 UTC  CROP  P32 P32_c01.jpg scan_box=904,1845,1085,1955 size=700x425
2026-12-02 08:32:42 UTC  CROP  P34 P34_c01.jpg scan_box=1457,1861,1549,1938 size=700x586
2026-12-02 08:32:43 UTC  CROP  P35 P35_c01.jpg scan_box=470,1923,710,1996 size=700x213
2026-12-02 08:32:43 UTC  CROP  P36 P36_c01.jpg scan_box=624,1935,999,2034 size=700x185
2026-12-02 08:32:43 UTC  CROP  P38 P38_c01.jpg scan_box=892,2025,1257,2104 size=700x152
2026-12-02 08:32:43 UTC  CROP  X01 X01_c01.jpg scan_box=919,831,1130,898 size=700x222 on=G03
2026-12-02 08:33:58 UTC  CROP  P21 P21_c02.jpg scan_box=1185,1087,1267,1149 size=700x529
2026-12-02 08:35:00 UTC  READINGS  places=35 letters=70 seen_sha256=a236ce1290d82add00b7377efe7450c45029cd37ddb61f137516fa3a33253e63
2026-12-02 08:38:27 UTC  APPLY  places=35 changed=6 page_sha256=55003b5f4474331123bd4dcd2e8fccdedacfcd1628a494f089d77f431b671fc7 answers_sha256=e1d9bd35da2372221b5d3363b835d01fe90e8ffb6d015dcf88880e80bf8fdc56 unknown_commands=0
2026-12-02 08:38:27 UTC  DONE  all conditions hold
2026-12-02 08:49:46 UTC  DONE  all conditions hold
2026-12-02 08:55:15 UTC  DONE  all conditions hold
```
