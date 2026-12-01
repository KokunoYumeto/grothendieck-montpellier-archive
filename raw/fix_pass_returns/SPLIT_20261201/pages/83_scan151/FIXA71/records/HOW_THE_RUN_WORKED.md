# How the run worked: FIXA71_83_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_151

Page: cote 83, scan 151. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:27:35 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=10
2026-12-01 15:27:58 UTC  CROP  P05 P05_c01.jpg scan_box=1409,525,1581,617 size=700x374
2026-12-01 15:27:59 UTC  CROP  P09 P09_c01.jpg scan_box=947,1262,1278,1391 size=700x273
2026-12-01 15:27:59 UTC  CROP  P10 P10_c01.jpg scan_box=1278,1373,1524,1462 size=700x253
2026-12-01 15:28:00 UTC  CROP  P11 P11_c01.jpg scan_box=1210,1462,1299,1549 size=700x684
2026-12-01 15:28:00 UTC  CROP  P13 P13_c01.jpg scan_box=413,1793,801,1904 size=700x200
2026-12-01 15:28:01 UTC  CROP  P14 P14_c01.jpg scan_box=1241,1783,1559,1901 size=700x260
2026-12-01 15:28:01 UTC  CROP  P15 P15_c01.jpg scan_box=529,1988,886,2095 size=700x210
2026-12-01 15:28:01 UTC  CROP  P15 P15_c02.jpg scan_box=879,1975,1169,2070 size=700x229
2026-12-01 15:28:02 UTC  CROP  P17 P17_c01.jpg scan_box=685,2068,901,2154 size=700x279
2026-12-01 15:28:02 UTC  CROP  P18 P18_c01.jpg scan_box=1342,2003,1508,2119 size=700x489
2026-12-01 15:28:02 UTC  CROP  P19 P19_c01.jpg scan_box=388,2158,739,2281 size=700x245
2026-12-01 15:28:03 UTC  CROP  P19 P19_c02.jpg scan_box=747,2161,985,2254 size=700x274
2026-12-01 15:28:03 UTC  CROP  P19 P19_c03.jpg scan_box=995,2146,1245,2248 size=700x286
2026-12-01 15:28:04 UTC  CROP  P19 P19_c04.jpg scan_box=1404,2131,1529,2237 size=700x594
2026-12-01 15:28:04 UTC  CROP  P20 P20_c01.jpg scan_box=7,1508,582,1963 size=700x554 on=page.jpg
2026-12-01 15:28:05 UTC  CROP  P20 P20_c02.jpg scan_box=299,1412,842,1875 size=700x597 on=page.jpg
2026-12-01 15:28:05 UTC  CROP  P20 P20_c03.jpg scan_box=7,1723,483,2099 size=700x553 on=page.jpg
2026-12-01 15:28:32 UTC  CROP  P09 P09_c02.jpg scan_box=1001,1334,1077,1386 size=700x479 on=G02
2026-12-01 15:28:32 UTC  CROP  P18 P18_c02.jpg scan_box=1357,2021,1479,2123 size=700x585 on=G04
2026-12-01 15:28:32 UTC  CROP  P19 P19_c05.jpg scan_box=398,2157,535,2272 size=700x588 on=G04
2026-12-01 15:28:33 UTC  CROP  P20 P20_c04.jpg scan_box=366,1544,794,1779 size=700x384 on=page.jpg
2026-12-01 15:28:33 UTC  CROP  P13 P13_c02.jpg scan_box=599,1790,804,1882 size=700x314
2026-12-01 15:28:52 UTC  READINGS  places=11 letters=14 seen_sha256=ca2847ba91ee2ac1730fec19539a24603ab15ac71796b923439c4c7d860d65e6
2026-12-01 15:29:35 UTC  CROP  P13 P13_c03.jpg scan_box=749,457,1137,564 size=700x193 on=G01
2026-12-01 15:29:35 UTC  CROP  P20 P20_c05.jpg scan_box=95,1843,439,2063 size=700x448 on=page.jpg
2026-12-01 15:29:36 UTC  CROP  P20 P20_c06.jpg scan_box=327,1719,638,1951 size=700x522 on=page.jpg
2026-12-01 15:29:36 UTC  CROP  P20 P20_c07.jpg scan_box=558,1591,794,1815 size=700x664 on=page.jpg
2026-12-01 15:29:37 UTC  CROP  P18 P18_c03.jpg scan_box=1330,1996,1529,2125 size=700x454 on=G03
2026-12-01 15:30:37 UTC  APPLY  places=11 changed=2 page_sha256=cfa63d249fcf60ab403ae43e0dbb35fbb58daf64ae24d863441534a90a59ee23 answers_sha256=ce7264b84a7a1048d63d818928e1ddc7ab81e9626e81ad4a1c4755732365bfc0 unknown_commands=0
2026-12-01 15:30:42 UTC  DONE  all conditions hold
2026-12-01 15:31:41 UTC  DONE  all conditions hold
```
