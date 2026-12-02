# How the run worked: Q67_10_67_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_10_67_056

Page: cote 67, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:24 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=20
2026-12-02 12:19:35 UTC  CROP  P03 P03_c01.jpg scan_box=232,579,424,650 size=700x259
2026-12-02 12:19:36 UTC  CROP  P04 P04_c01.jpg scan_box=394,526,715,623 size=700x212
2026-12-02 12:19:36 UTC  CROP  P05 P05_c01.jpg scan_box=454,1061,610,1137 size=700x341
2026-12-02 12:19:36 UTC  CROP  P07 P07_c01.jpg scan_box=261,1276,642,1375 size=700x182
2026-12-02 12:19:36 UTC  CROP  P09 P09_c01.jpg scan_box=271,1374,658,1485 size=700x201
2026-12-02 12:19:36 UTC  CROP  P12 P12_c01.jpg scan_box=1025,1678,1193,1748 size=700x292
2026-12-02 12:19:36 UTC  CROP  P13 P13_c01.jpg scan_box=1195,1612,1396,1763 size=700x526
2026-12-02 12:19:37 UTC  CROP  P14 P14_c01.jpg scan_box=497,1824,560,1890 size=668x700
2026-12-02 12:19:37 UTC  CROP  P15 P15_c01.jpg scan_box=621,1795,717,1880 size=700x620
2026-12-02 12:19:37 UTC  CROP  P16 P16_c01.jpg scan_box=1353,1728,1511,1821 size=700x412
2026-12-02 12:19:37 UTC  CROP  P17 P17_c01.jpg scan_box=1489,1765,1622,1851 size=700x453
2026-12-02 12:19:37 UTC  CROP  P18 P18_c01.jpg scan_box=488,1893,704,1995 size=700x331
2026-12-02 12:19:38 UTC  CROP  P19 P19_c01.jpg scan_box=1164,1857,1323,1949 size=700x405
2026-12-02 12:19:38 UTC  CROP  P20 P20_c01.jpg scan_box=648,1998,721,2078 size=639x700
2026-12-02 12:20:39 UTC  CROP  P21 P21_c01.jpg scan_box=19,165,345,571 size=562x700
2026-12-02 12:20:39 UTC  CROP  P21 P21_c02.jpg scan_box=231,13,519,301 size=700x700
2026-12-02 12:20:39 UTC  CROP  P22 P22_c01.jpg scan_box=19,750,355,1277 size=446x700 on=page.jpg
2026-12-02 12:20:39 UTC  CROP  P23 P23_c01.jpg scan_box=5,1369,314,1749 size=569x700 on=G02
2026-12-02 12:20:39 UTC  CROP  P24 P24_c01.jpg scan_box=33,1817,224,2083 size=503x700
2026-12-02 12:22:27 UTC  READINGS  places=18 letters=35 seen_sha256=e55f94b91aa4b05dcf4a735b749a31f1bad9eb3fda08ad64011fb1751bde79bc
2026-12-02 12:24:04 UTC  CROP  P07 P07_c02.jpg scan_box=664,1277,1009,1356 size=700x160
2026-12-02 12:24:04 UTC  CROP  P09 P09_c02.jpg scan_box=1298,1255,1569,1348 size=700x240
2026-12-02 12:26:45 UTC  APPLY  places=18 changed=7 page_sha256=f41051d18a87601bed0781e3cabc2a927e12cb5dcb68d54142c6f8d076fdfc36 answers_sha256=83515c46ff5a14abb41036a806c003940beb09da809c2b376cfa77b9f3900c85 unknown_commands=0
2026-12-02 12:26:46 UTC  DONE  all conditions hold
2026-12-02 13:02:41 UTC  DONE  all conditions hold
```
