# How the run worked: Q14_14_14_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_14_14_096

Page: cote 14, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:55 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 12:27:37 UTC  CROP  P01 P01_c01.jpg scan_box=22,59,178,146 size=700x390
2026-12-02 12:27:37 UTC  CROP  P01 P01_c02.jpg scan_box=18,176,326,381 size=700x466
2026-12-02 12:27:37 UTC  CROP  P02 P02_c01.jpg scan_box=552,65,766,174 size=700x357
2026-12-02 12:27:38 UTC  CROP  P02 P02_c02.jpg scan_box=935,80,1268,160 size=700x168
2026-12-02 12:27:38 UTC  CROP  P03 P03_c01.jpg scan_box=947,166,1296,250 size=700x168
2026-12-02 12:27:38 UTC  CROP  P04 P04_c01.jpg scan_box=1268,264,1557,337 size=700x177
2026-12-02 12:27:38 UTC  CROP  P05 P05_c01.jpg scan_box=852,349,1331,443 size=700x137
2026-12-02 12:27:39 UTC  CROP  P06 P06_c01.jpg scan_box=1468,528,1661,660 size=700x479
2026-12-02 12:27:39 UTC  CROP  P07 P07_c01.jpg scan_box=1070,713,1584,857 size=700x196
2026-12-02 12:27:39 UTC  CROP  P08 P08_c01.jpg scan_box=632,851,870,949 size=700x288
2026-12-02 12:27:39 UTC  CROP  P09 P09_c01.jpg scan_box=587,1040,747,1113 size=700x319
2026-12-02 12:27:39 UTC  CROP  P10 P10_c01.jpg scan_box=234,1256,1060,1360 size=700x88 on=G03
2026-12-02 12:28:05 UTC  CROP  P11 P11_c01.jpg scan_box=239,1360,806,1490 size=700x160
2026-12-02 12:28:05 UTC  CROP  P12 P12_c01.jpg scan_box=343,1460,700,1569 size=700x214
2026-12-02 12:28:05 UTC  CROP  P13 P13_c01.jpg scan_box=458,1595,689,1676 size=700x245
2026-12-02 12:28:06 UTC  CROP  P14 P14_c01.jpg scan_box=249,1690,638,1804 size=700x205
2026-12-02 12:28:06 UTC  CROP  P14 P14_c02.jpg scan_box=261,1818,632,1910 size=700x174
2026-12-02 12:28:06 UTC  CROP  P15 P15_c01.jpg scan_box=1100,1651,1399,1744 size=700x218
2026-12-02 12:28:06 UTC  CROP  P17 P17_c01.jpg scan_box=808,1830,975,1926 size=700x402
2026-12-02 12:28:06 UTC  CROP  P21 P21_c01.jpg scan_box=931,1946,1182,2030 size=700x234 on=G05
2026-12-02 12:28:07 UTC  CROP  P23 P23_c01.jpg scan_box=266,2086,474,2127 size=700x138
2026-12-02 12:28:07 UTC  CROP  P24 P24_c01.jpg scan_box=1339,92,1612,164 size=700x185 on=G01
2026-12-02 12:28:07 UTC  CROP  P25 P25_c01.jpg scan_box=39,2053,107,2117 size=700x659 on=G05
2026-12-02 12:29:13 UTC  CROP  P06 P06_c02.jpg scan_box=784,511,938,630 size=700x541 on=G02
2026-12-02 12:29:13 UTC  CROP  P07 P07_c02.jpg scan_box=936,644,1116,729 size=700x331
2026-12-02 12:29:13 UTC  CROP  P10 P10_c02.jpg scan_box=253,1259,469,1360 size=700x327 on=G03
2026-12-02 12:29:14 UTC  CROP  P21 P21_c02.jpg scan_box=1206,1938,1565,2010 size=700x140 on=G05
2026-12-02 12:29:14 UTC  CROP  P25 P25_c02.jpg scan_box=1340,992,1571,1229 size=682x700 on=G02
2026-12-02 12:30:22 UTC  READINGS  places=20 letters=39 seen_sha256=cbcf4c9df4760b98e542fea65cc8b12563eba9c9f348f0e159b9240eda491948
2026-12-02 12:31:30 UTC  CROP  P25 P25_c03.jpg scan_box=1361,718,1515,807 size=700x405 on=G02
2026-12-02 12:31:30 UTC  CROP  P10 P10_c03.jpg scan_box=977,1261,1077,1330 size=700x483 on=G03
2026-12-02 12:34:18 UTC  APPLY  places=20 changed=11 page_sha256=2626450702ffb0c3f79b3b87f7cd58c4a81aa2d86da8774f147ad461b1552985 answers_sha256=7893fd95f374f75017bd38ee7ce7f992520947116caa24ec79c611ea54779f9c unknown_commands=0
2026-12-02 12:34:18 UTC  DONE  all conditions hold
2026-12-02 13:02:31 UTC  DONE  all conditions hold
```
