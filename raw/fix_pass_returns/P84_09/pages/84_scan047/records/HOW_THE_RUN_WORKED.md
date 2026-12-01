# How the run worked: P84_09_84_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_09_84_047

Page: cote 84, scan 47. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:38:11 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=21
2026-12-01 18:39:16 UTC  CROP  P01 P01_c01.jpg scan_box=523,83,848,184 size=700x218
2026-12-01 18:39:16 UTC  CROP  P02 P02_c01.jpg scan_box=824,216,948,304 size=700x497
2026-12-01 18:39:17 UTC  CROP  P03 P03_c01.jpg scan_box=442,398,810,516 size=700x224
2026-12-01 18:39:17 UTC  CROP  P05 P05_c01.jpg scan_box=314,666,410,732 size=700x481
2026-12-01 18:39:18 UTC  CROP  P06 P06_c01.jpg scan_box=328,733,720,824 size=700x162
2026-12-01 18:39:19 UTC  CROP  P07 P07_c01.jpg scan_box=470,801,619,875 size=700x348
2026-12-01 18:39:19 UTC  CROP  P10 P10_c01.jpg scan_box=1250,842,1549,928 size=700x201
2026-12-01 18:39:20 UTC  CROP  P11 P11_c01.jpg scan_box=949,1034,1082,1104 size=700x368
2026-12-01 18:39:20 UTC  CROP  P13 P13_c01.jpg scan_box=798,1287,1042,1365 size=700x224
2026-12-01 18:39:20 UTC  CROP  P13 P13_c02.jpg scan_box=998,1384,1295,1466 size=700x193
2026-12-01 18:39:21 UTC  CROP  P15 P15_c01.jpg scan_box=222,1722,712,1814 size=700x131
2026-12-01 18:39:21 UTC  CROP  P17 P17_c01.jpg scan_box=1240,1712,1603,1832 size=700x231
2026-12-01 18:39:22 UTC  CROP  P19 P19_c01.jpg scan_box=1231,1812,1669,1900 size=700x141
2026-12-01 18:39:22 UTC  CROP  P20 P20_c01.jpg scan_box=507,1882,1112,2012 size=700x150
2026-12-01 18:39:23 UTC  CROP  P20 P20_c02.jpg scan_box=544,1997,990,2066 size=700x108
2026-12-01 18:39:23 UTC  CROP  P20 P20_c03.jpg scan_box=963,1970,1359,2053 size=700x147
2026-12-01 18:39:24 UTC  CROP  P21 P21_c01.jpg scan_box=1178,2051,1362,2135 size=700x320
2026-12-01 18:39:24 UTC  CROP  P22 P22_c01.jpg scan_box=20,2316,128,2369 size=700x344
2026-12-01 18:40:39 UTC  READINGS  places=16 letters=32 seen_sha256=4f70339d81113d91b075010aff6a5b94e3429a3ad7c60e5359b97ae012d718b1
2026-12-01 18:41:31 UTC  CROP  P17 P17_c02.jpg scan_box=694,2175,755,2228 size=700x608 on=G06
2026-12-01 18:43:40 UTC  APPLY  places=16 changed=3 page_sha256=3b8c90f10d52cc8a851c3812675bbbc00cf8e3af61b7285f8b08468aa0578de8 answers_sha256=b928d9072923b1a20769b647d2e7335b228694ef2af9d1138eaabcab31351f86 unknown_commands=0
2026-12-01 18:43:40 UTC  DONE  all conditions hold
```
