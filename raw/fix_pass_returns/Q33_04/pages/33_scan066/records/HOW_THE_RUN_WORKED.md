# How the run worked: Q33_04_33_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_04_33_066

Page: cote 33, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:00 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=31
2026-12-02 11:35:17 UTC  CROP  P01 P01_c01.jpg scan_box=429,99,507,160 size=700x547
2026-12-02 11:35:18 UTC  CROP  P02 P02_c01.jpg scan_box=408,176,665,233 size=700x155
2026-12-02 11:35:18 UTC  CROP  P05 P05_c01.jpg scan_box=343,374,506,455 size=700x348
2026-12-02 11:35:18 UTC  CROP  P06 P06_c01.jpg scan_box=273,524,874,623 size=700x115
2026-12-02 11:35:19 UTC  CROP  P06 P06_c02.jpg scan_box=862,519,1654,613 size=700x83
2026-12-02 11:35:19 UTC  CROP  P10 P10_c01.jpg scan_box=892,877,1025,1009 size=700x695
2026-12-02 11:35:19 UTC  CROP  P11 P11_c01.jpg scan_box=1110,864,1285,1006 size=700x568
2026-12-02 11:35:20 UTC  CROP  P12 P12_c01.jpg scan_box=1100,984,1515,1077 size=700x157
2026-12-02 11:35:20 UTC  CROP  P13 P13_c01.jpg scan_box=292,1120,578,1200 size=700x196
2026-12-02 11:35:20 UTC  CROP  P14 P14_c01.jpg scan_box=1085,1073,1285,1201 size=700x448
2026-12-02 11:35:21 UTC  CROP  P15 P15_c01.jpg scan_box=554,1273,732,1396 size=700x484
2026-12-02 11:35:21 UTC  CROP  P16 P16_c01.jpg scan_box=760,1292,1048,1395 size=700x250
2026-12-02 11:35:21 UTC  CROP  P17 P17_c01.jpg scan_box=1410,1285,1623,1382 size=700x319
2026-12-02 11:35:22 UTC  CROP  P18 P18_c01.jpg scan_box=687,1290,1032,1570 size=700x568
2026-12-02 11:35:22 UTC  CROP  P19 P19_c01.jpg scan_box=554,1564,891,1674 size=700x228
2026-12-02 11:35:22 UTC  CROP  P19 P19_c02.jpg scan_box=891,1563,1237,1669 size=700x214
2026-12-02 11:35:22 UTC  CROP  P22 P22_c01.jpg scan_box=750,1747,1138,1829 size=700x148
2026-12-02 11:35:22 UTC  CROP  P23 P23_c01.jpg scan_box=1334,1812,1542,1886 size=700x249
2026-12-02 11:35:23 UTC  CROP  P24 P24_c01.jpg scan_box=1065,1877,1293,1960 size=700x255
2026-12-02 11:35:23 UTC  CROP  P25 P25_c01.jpg scan_box=1324,1888,1494,1972 size=700x346
2026-12-02 11:35:23 UTC  CROP  P26 P26_c01.jpg scan_box=1298,1963,1639,2051 size=700x181
2026-12-02 11:35:23 UTC  CROP  P26 P26_c02.jpg scan_box=791,2034,941,2113 size=700x369
2026-12-02 11:35:23 UTC  CROP  P27 P27_c01.jpg scan_box=990,2033,1083,2111 size=700x587
2026-12-02 11:35:23 UTC  CROP  P28 P28_c01.jpg scan_box=1078,2035,1201,2107 size=700x410
2026-12-02 11:35:24 UTC  CROP  P29 P29_c01.jpg scan_box=944,2123,1146,2189 size=700x229
2026-12-02 11:35:24 UTC  CROP  P32 P32_c01.jpg scan_box=113,603,440,855 size=700x539 on=page.jpg
2026-12-02 11:35:24 UTC  CROP  P33 P33_c01.jpg scan_box=213,1793,556,2131 size=700x690 on=G04
2026-12-02 11:35:24 UTC  CROP  P34 P34_c01.jpg scan_box=38,2140,629,2204 size=700x76 on=G04
2026-12-02 11:37:05 UTC  CROP  P06 P06_c03.jpg scan_box=427,560,991,625 size=700x81
2026-12-02 11:37:05 UTC  CROP  P34 P34_c02.jpg scan_box=256,2141,374,2203 size=700x368 on=G04
2026-12-02 11:38:11 UTC  READINGS  places=26 letters=48 seen_sha256=1ce81f29f319910009f1c6727988ba4a2facfd3004c566193e171f1c062e005c
2026-12-02 11:39:55 UTC  CROP  P33 P33_c02.jpg scan_box=411,1848,543,2031 size=505x700 on=G04
2026-12-02 11:41:48 UTC  APPLY  places=26 changed=16 page_sha256=f3521d6ebe026131423dfd615d9c928ffcbcc02db350ef7073957139dd2ecb4d answers_sha256=9ad3e014ab7dba292736f0289ef56ec96657198fc43390055f509bb142ce8367 unknown_commands=0
2026-12-02 11:41:48 UTC  DONE  all conditions hold
2026-12-02 12:10:42 UTC  DONE  all conditions hold
```
