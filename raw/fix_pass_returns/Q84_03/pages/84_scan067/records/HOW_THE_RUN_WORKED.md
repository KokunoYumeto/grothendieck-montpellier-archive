# How the run worked: Q84_03_84_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_03_84_067

Page: cote 84, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:13:26 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=25
2026-12-02 12:15:48 UTC  CROP  P01 P01_c01.jpg scan_box=728,83,986,159 size=700x206
2026-12-02 12:15:48 UTC  CROP  P02 P02_c01.jpg scan_box=295,184,366,226 size=700x414
2026-12-02 12:15:49 UTC  CROP  P03 P03_c01.jpg scan_box=1298,170,1368,237 size=700x670
2026-12-02 12:15:49 UTC  CROP  P04 P04_c01.jpg scan_box=1424,166,1525,231 size=700x450
2026-12-02 12:15:49 UTC  CROP  P06 P06_c01.jpg scan_box=560,307,816,419 size=700x306
2026-12-02 12:15:49 UTC  CROP  P07 P07_c01.jpg scan_box=529,459,933,554 size=700x165
2026-12-02 12:15:50 UTC  CROP  P09 P09_c01.jpg scan_box=492,658,636,722 size=700x311
2026-12-02 12:15:50 UTC  CROP  P10 P10_c01.jpg scan_box=765,648,850,711 size=700x519
2026-12-02 12:15:50 UTC  CROP  P12 P12_c01.jpg scan_box=567,701,859,812 size=700x266
2026-12-02 12:15:50 UTC  CROP  P13 P13_c01.jpg scan_box=666,805,912,889 size=700x239
2026-12-02 12:15:51 UTC  CROP  P15 P15_c01.jpg scan_box=178,1057,283,1143 size=700x573
2026-12-02 12:15:51 UTC  CROP  P16 P16_c01.jpg scan_box=792,1007,891,1096 size=700x629
2026-12-02 12:15:51 UTC  CROP  P17 P17_c01.jpg scan_box=639,1120,779,1252 size=700x660
2026-12-02 12:15:51 UTC  CROP  P17 P17_c02.jpg scan_box=940,1202,1139,1327 size=700x440
2026-12-02 12:15:51 UTC  CROP  P19 P19_c01.jpg scan_box=871,1312,1195,1402 size=700x194
2026-12-02 12:15:52 UTC  CROP  P20 P20_c01.jpg scan_box=509,1473,710,1587 size=700x397
2026-12-02 12:15:52 UTC  CROP  P21 P21_c01.jpg scan_box=957,1689,1353,1788 size=700x175
2026-12-02 12:15:52 UTC  CROP  P22 P22_c01.jpg scan_box=587,1906,829,2004 size=700x283
2026-12-02 12:15:52 UTC  CROP  P23 P23_c01.jpg scan_box=580,2065,910,2169 size=700x221
2026-12-02 12:15:53 UTC  CROP  P23 P23_c02.jpg scan_box=917,2060,1121,2146 size=700x295
2026-12-02 12:15:53 UTC  CROP  P25 P25_c01.jpg scan_box=1236,2247,1405,2319 size=700x298
2026-12-02 12:15:53 UTC  CROP  P26 P26_c01.jpg scan_box=1125,334,1469,473 size=700x283 on=G01
2026-12-02 12:15:53 UTC  CROP  P26 P26_c02.jpg scan_box=1440,396,1660,522 size=700x401 on=G01
2026-12-02 12:17:51 UTC  READINGS  places=23 letters=43 seen_sha256=553c4f05ce9edcdfb8381deecd485f675f59205b17ec8eb7e7fa9e2fa8adb7a8
2026-12-02 12:21:15 UTC  APPLY  places=23 changed=11 page_sha256=898dc5117997dd56ee462522c4cb2b407166830b88301269bac4a34bc853cdf4 answers_sha256=4895f30a206621645c4c0715aa21ee1589a07c6eff283f1c09b2af9ecab1ba75 unknown_commands=0
2026-12-02 12:21:16 UTC  DONE  all conditions hold
2026-12-02 13:00:04 UTC  DONE  all conditions hold
```
