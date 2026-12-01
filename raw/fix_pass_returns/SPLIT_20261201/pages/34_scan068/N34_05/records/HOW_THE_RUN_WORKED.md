# How the run worked: N34_05_34_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_05_34_068

Page: cote 34, scan 68. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:01:34 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-01 18:02:52 UTC  CROP  P04 P04_c01.jpg scan_box=1134,75,1582,164 size=700x139
2026-12-01 18:02:53 UTC  CROP  P06 P06_c01.jpg scan_box=504,181,729,264 size=700x258
2026-12-01 18:02:53 UTC  CROP  P07 P07_c01.jpg scan_box=927,145,1296,211 size=700x125
2026-12-01 18:02:54 UTC  CROP  P07 P07_c02.jpg scan_box=1258,135,1433,215 size=700x320
2026-12-01 18:02:54 UTC  CROP  P11 P11_c01.jpg scan_box=500,505,691,620 size=700x421
2026-12-01 18:02:54 UTC  CROP  P11 P11_c02.jpg scan_box=655,517,749,606 size=700x663
2026-12-01 18:02:55 UTC  CROP  P12 P12_c01.jpg scan_box=1482,600,1614,696 size=700x509
2026-12-01 18:02:55 UTC  CROP  P17 P17_c01.jpg scan_box=653,1177,1248,1282 size=700x124
2026-12-01 18:02:55 UTC  CROP  P22 P22_c01.jpg scan_box=846,1694,1042,1782 size=700x314
2026-12-01 18:02:55 UTC  CROP  P24 P24_c01.jpg scan_box=571,1749,752,1819 size=700x271
2026-12-01 18:02:56 UTC  CROP  P24 P24_c02.jpg scan_box=735,1751,848,1826 size=700x465
2026-12-01 18:02:56 UTC  CROP  P25 P25_c01.jpg scan_box=934,1742,1328,1860 size=700x210
2026-12-01 18:04:24 UTC  READINGS  places=10 letters=18 seen_sha256=71d6764d1f4865a6ddfda3ca845b9b36cad2649084514d577d34bfdc1c578b35
2026-12-01 18:06:09 UTC  CROP  P06 P06_c02.jpg scan_box=678,181,877,263 size=700x288
2026-12-01 18:06:09 UTC  CROP  P22 P22_c02.jpg scan_box=475,1817,596,1912 size=700x550
2026-12-01 18:07:51 UTC  APPLY  places=10 changed=3 page_sha256=2ea942c0d221bde3547990cf0cfeac36580fe510609fefa1d44c1ae6cc35a878 answers_sha256=4fc736d8f1feafda8ae667799ed9680a2f135274557e3daaa5cf01356f645e65 unknown_commands=0
2026-12-01 18:07:51 UTC  DONE  all conditions hold
2026-12-01 18:09:57 UTC  APPLY  places=10 changed=3 page_sha256=a47287eda5c6a84054ebe44e6a22f8291ad372810c823f33f6ccf693f3d513ec answers_sha256=27b24c17bea3af206352c15d05c6d83e10c5f3e6c75b771b08e18375d1b15990 unknown_commands=0
2026-12-01 18:09:57 UTC  DONE  all conditions hold
2026-12-01 18:11:07 UTC  DONE  all conditions hold
```
