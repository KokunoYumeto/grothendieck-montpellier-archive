# How the run worked: Q134x2_22_134-2_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_22_134-2_095

Page: cote 134-2, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 13:31:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P03 (none (G03 x1.00)).

## The log

```
2026-12-02 13:18:15 UTC  PLACES  places=11 pictures=8 his=0 placed_by_map=23
2026-12-02 13:19:54 UTC  CROP  P01 P01_c01.jpg scan_box=0,67,96,184 size=574x700 on=page.jpg
2026-12-02 13:19:55 UTC  CROP  P09 P09_c01.jpg scan_box=632,1291,727,1367 size=700x560
2026-12-02 13:19:55 UTC  CROP  P13 P13_c01.jpg scan_box=686,1368,823,1464 size=700x491
2026-12-02 13:19:55 UTC  CROP  P14 P14_c01.jpg scan_box=183,1541,283,1585 size=700x308
2026-12-02 13:19:56 UTC  CROP  P18 P18_c01.jpg scan_box=698,1916,808,1960 size=700x280
2026-12-02 13:19:56 UTC  CROP  P19 P19_c01.jpg scan_box=545,1939,609,2044 size=427x700
2026-12-02 13:19:57 UTC  CROP  P19 P19_c02.jpg scan_box=830,1953,892,2027 size=586x700
2026-12-02 13:19:57 UTC  CROP  P20 P20_c01.jpg scan_box=281,2040,336,2119 size=487x700
2026-12-02 13:19:58 UTC  CROP  P21 P21_c01.jpg scan_box=338,2028,633,2091 size=700x149
2026-12-02 13:19:58 UTC  CROP  P23 P23_c01.jpg scan_box=529,2149,606,2218 size=700x627
2026-12-02 13:19:59 UTC  CROP  P23 P23_c02.jpg scan_box=980,2146,1069,2234 size=700x692
2026-12-02 13:19:59 UTC  CROP  P24 P24_c01.jpg scan_box=1460,1123,1570,1186 size=700x401 on=G04
2026-12-02 13:19:59 UTC  CROP  P24 P24_c02.jpg scan_box=1311,1183,1361,1245 size=565x700 on=G04
2026-12-02 13:22:33 UTC  READINGS  places=11 letters=11 seen_sha256=eccd62b41c404b684560230cc7ac4c11876ec61989e51590d5b8f1cc2d2bbab3
2026-12-02 13:28:28 UTC  APPLY  places=11 changed=7 page_sha256=d0ef109fd694f86f1e9512304c522216b8357c394aba3f00100ff82f25640058 answers_sha256=46035e534138ec85b19fb3b7dc16e08d55934a537f7b4af7f53cd50450763c90 unknown_commands=0
2026-12-02 13:28:28 UTC  DONE  all conditions hold
2026-12-02 13:31:05 UTC  DONE  all conditions hold
```
