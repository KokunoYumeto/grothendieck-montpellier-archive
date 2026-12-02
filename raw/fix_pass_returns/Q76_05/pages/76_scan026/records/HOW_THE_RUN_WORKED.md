# How the run worked: Q76_05_76_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_05_76_026

Page: cote 76, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:25 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=29
2026-12-02 12:24:45 UTC  CROP  P01 P01_c01.jpg scan_box=739,91,836,156 size=700x469
2026-12-02 12:24:45 UTC  CROP  P03 P03_c01.jpg scan_box=1407,166,1512,261 size=700x633
2026-12-02 12:24:45 UTC  CROP  P04 P04_c01.jpg scan_box=655,281,899,354 size=700x209
2026-12-02 12:24:46 UTC  CROP  P07 P07_c01.jpg scan_box=1044,436,1154,487 size=700x325
2026-12-02 12:24:46 UTC  CROP  P08 P08_c01.jpg scan_box=400,605,551,663 size=700x269
2026-12-02 12:24:46 UTC  CROP  P09 P09_c01.jpg scan_box=1343,664,1596,782 size=700x326
2026-12-02 12:24:46 UTC  CROP  P11 P11_c01.jpg scan_box=526,949,977,1057 size=700x168
2026-12-02 12:24:47 UTC  CROP  P11 P11_c02.jpg scan_box=974,950,1258,1056 size=700x261
2026-12-02 12:24:47 UTC  CROP  P13 P13_c01.jpg scan_box=1239,1117,1442,1261 size=700x497
2026-12-02 12:24:47 UTC  CROP  P14 P14_c01.jpg scan_box=357,1284,764,1391 size=700x184
2026-12-02 12:24:47 UTC  CROP  P14 P14_c02.jpg scan_box=1007,1288,1380,1391 size=700x193
2026-12-02 12:24:48 UTC  CROP  P17 P17_c01.jpg scan_box=871,1500,1131,1604 size=700x280
2026-12-02 12:24:48 UTC  CROP  P18 P18_c01.jpg scan_box=1519,1469,1620,1575 size=667x700
2026-12-02 12:24:48 UTC  CROP  P18 P18_c02.jpg scan_box=293,1570,991,1638 size=700x68
2026-12-02 12:24:48 UTC  CROP  P19 P19_c01.jpg scan_box=854,1562,1018,1618 size=700x239
2026-12-02 12:24:49 UTC  CROP  P20 P20_c01.jpg scan_box=1291,1584,1598,1684 size=700x228
2026-12-02 12:24:49 UTC  CROP  P22 P22_c01.jpg scan_box=448,1918,924,2053 size=700x199
2026-12-02 12:24:49 UTC  CROP  P23 P23_c01.jpg scan_box=906,2017,1630,2104 size=700x84
2026-12-02 12:24:49 UTC  CROP  P24 P24_c01.jpg scan_box=1446,2106,1573,2163 size=700x314
2026-12-02 12:24:50 UTC  CROP  P26 P26_c01.jpg scan_box=384,2155,635,2262 size=700x298
2026-12-02 12:26:48 UTC  READINGS  places=17 letters=32 seen_sha256=6ff41ecb9cab283ef96ad6dbc221fc95d54e074e59fa3fb2944e2764239fb233
2026-12-02 12:29:47 UTC  APPLY  places=17 changed=6 page_sha256=634afadc4377673fce30e5711faad660c8cd0773f468d329fcf183be9e15166e answers_sha256=83a688d2bf99e9e49514f562a5e63acdf450231ed89493e042717aa41242c22d unknown_commands=0
2026-12-02 12:29:47 UTC  DONE  all conditions hold
2026-12-02 12:57:33 UTC  DONE  all conditions hold
```
