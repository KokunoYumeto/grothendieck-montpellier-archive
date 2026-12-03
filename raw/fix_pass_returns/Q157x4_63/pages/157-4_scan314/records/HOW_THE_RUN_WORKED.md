# How the run worked: Q157x4_63_157-4_314

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_63_157-4_314

Page: cote 157-4, scan 314. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:43 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=20
2026-12-03 15:37:05 UTC  CROP  P01 P01_c01.jpg scan_box=1301,301,1389,348 size=700x374
2026-12-03 15:37:05 UTC  CROP  P02 P02_c01.jpg scan_box=1422,618,1568,682 size=700x307
2026-12-03 15:37:06 UTC  CROP  P04 P04_c01.jpg scan_box=1052,709,1218,809 size=700x422
2026-12-03 15:37:06 UTC  CROP  P05 P05_c01.jpg scan_box=566,1095,666,1196 size=693x700
2026-12-03 15:37:06 UTC  CROP  P06 P06_c01.jpg scan_box=933,1250,1291,1378 size=700x250
2026-12-03 15:37:07 UTC  CROP  P07 P07_c01.jpg scan_box=1464,1339,1662,1416 size=700x272
2026-12-03 15:37:07 UTC  CROP  P09 P09_c01.jpg scan_box=854,1482,1116,1593 size=700x297
2026-12-03 15:37:07 UTC  CROP  P10 P10_c01.jpg scan_box=1259,1458,1398,1562 size=700x524
2026-12-03 15:37:08 UTC  CROP  P11 P11_c01.jpg scan_box=266,1621,478,1742 size=700x400
2026-12-03 15:37:08 UTC  CROP  P12 P12_c01.jpg scan_box=712,1565,1016,1665 size=700x230
2026-12-03 15:37:09 UTC  CROP  P13 P13_c01.jpg scan_box=679,1781,777,1852 size=700x507
2026-12-03 15:37:09 UTC  CROP  P14 P14_c01.jpg scan_box=844,1711,1256,1874 size=700x277
2026-12-03 15:37:10 UTC  CROP  P15 P15_c01.jpg scan_box=831,1855,1097,1919 size=700x168
2026-12-03 15:37:11 UTC  CROP  P17 P17_c01.jpg scan_box=1345,1881,1491,1977 size=700x460
2026-12-03 15:37:11 UTC  CROP  P18 P18_c01.jpg scan_box=769,2040,866,2160 size=566x700
2026-12-03 15:37:12 UTC  CROP  P19 P19_c01.jpg scan_box=685,2135,821,2206 size=700x365
2026-12-03 15:37:12 UTC  CROP  P20 P20_c01.jpg scan_box=682,2193,928,2343 size=700x427
2026-12-03 15:38:51 UTC  READINGS  places=17 letters=17 seen_sha256=e66385cd278de751c9e4433d53f3fe416d97b6db40ce45b860a41af1689f6ed9
2026-12-03 15:41:00 UTC  CROP  P07 P07_c02.jpg scan_box=1538,1339,1633,1397 size=700x427
2026-12-03 15:41:00 UTC  CROP  P18 P18_c02.jpg scan_box=759,2032,945,2178 size=700x549
2026-12-03 15:41:00 UTC  CROP  P12 P12_c02.jpg scan_box=297,889,585,987 size=700x238 on=G02
2026-12-03 15:42:55 UTC  CROP  X01 X01_c01.jpg scan_box=506,1960,694,2088 size=700x477 on=G04
2026-12-03 15:45:15 UTC  APPLY  places=17 changed=13 page_sha256=97374f0b3443c856aa824f088d9db8d544e6a526ad9f7e721063714523b97569 answers_sha256=e5f4772859f5293c68a52da03c700f8d6b015af9d58173145ed4ccba8636e851 unknown_commands=0
2026-12-03 15:45:15 UTC  DONE  all conditions hold
```
