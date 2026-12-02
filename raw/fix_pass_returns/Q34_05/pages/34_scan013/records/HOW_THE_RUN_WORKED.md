# How the run worked: Q34_05_34_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_05_34_013

Page: cote 34, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:03 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=29
2026-12-02 12:31:59 UTC  CROP  P01 P01_c01.jpg scan_box=468,162,719,275 size=700x315
2026-12-02 12:31:59 UTC  CROP  P01 P01_c02.jpg scan_box=879,110,1102,284 size=700x546
2026-12-02 12:31:59 UTC  CROP  P02 P02_c01.jpg scan_box=291,311,362,366 size=700x542
2026-12-02 12:31:59 UTC  CROP  P03 P03_c01.jpg scan_box=1421,292,1622,373 size=700x282
2026-12-02 12:31:59 UTC  CROP  P04 P04_c01.jpg scan_box=391,408,481,459 size=700x397
2026-12-02 12:32:00 UTC  CROP  P07 P07_c01.jpg scan_box=294,521,373,584 size=700x558
2026-12-02 12:32:00 UTC  CROP  P08 P08_c01.jpg scan_box=558,502,628,578 size=645x700
2026-12-02 12:32:00 UTC  CROP  P10 P10_c01.jpg scan_box=1284,493,1509,585 size=700x286
2026-12-02 12:32:00 UTC  CROP  P11 P11_c01.jpg scan_box=1129,638,1299,730 size=700x379
2026-12-02 12:32:00 UTC  CROP  P12 P12_c01.jpg scan_box=608,719,1150,864 size=700x187
2026-12-02 12:32:01 UTC  CROP  P12 P12_c02.jpg scan_box=1416,721,1615,864 size=700x503
2026-12-02 12:32:01 UTC  CROP  P14 P14_c01.jpg scan_box=791,1005,958,1062 size=700x239
2026-12-02 12:32:01 UTC  CROP  P19 P19_c01.jpg scan_box=652,1271,1085,1366 size=700x154
2026-12-02 12:32:01 UTC  CROP  P20 P20_c01.jpg scan_box=750,1402,976,1490 size=700x273
2026-12-02 12:32:01 UTC  CROP  P20 P20_c02.jpg scan_box=1019,1369,1278,1460 size=700x246
2026-12-02 12:32:02 UTC  CROP  P21 P21_c01.jpg scan_box=1028,1423,1276,1476 size=700x150
2026-12-02 12:32:02 UTC  CROP  P22 P22_c01.jpg scan_box=597,1538,992,1659 size=700x214
2026-12-02 12:32:02 UTC  CROP  P23 P23_c01.jpg scan_box=631,1676,923,1779 size=700x247
2026-12-02 12:32:02 UTC  CROP  P24 P24_c01.jpg scan_box=327,1788,852,1881 size=700x124
2026-12-02 12:32:02 UTC  CROP  P25 P25_c01.jpg scan_box=520,1867,629,1936 size=700x443
2026-12-02 12:32:03 UTC  CROP  P27 P27_c01.jpg scan_box=838,1862,950,1932 size=700x438
2026-12-02 12:32:03 UTC  CROP  P29 P29_c01.jpg scan_box=496,1984,936,2121 size=700x218
2026-12-02 12:32:03 UTC  CROP  P29 P29_c02.jpg scan_box=1339,1930,1621,2041 size=700x276
2026-12-02 12:32:03 UTC  CROP  P30 P30_c01.jpg scan_box=1275,1371,1647,1541 size=700x320 on=G04
2026-12-02 12:34:01 UTC  CROP  P23 P23_c02.jpg scan_box=910,1661,1365,1759 size=700x151
2026-12-02 12:34:55 UTC  READINGS  places=20 letters=40 seen_sha256=581deef28f7fccddf6186f5888cdc19d74eb147986301efd997a278e238b2b2b
2026-12-02 12:38:22 UTC  APPLY  places=20 changed=8 page_sha256=9a368914874aeef752266e3727e0a1e2fe1cba129833939ed9a55dbfe85dd29a answers_sha256=ea1785cdd143399477e46cefdea4fee1431ddbc862da3801a42d6667520b4617 unknown_commands=0
2026-12-02 12:38:23 UTC  DONE  all conditions hold
2026-12-02 12:51:20 UTC  DONE  all conditions hold
2026-12-02 12:52:15 UTC  DONE  all conditions hold
```
