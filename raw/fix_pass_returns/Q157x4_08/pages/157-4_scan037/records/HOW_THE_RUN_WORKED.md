# How the run worked: Q157x4_08_157-4_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_08_157-4_037

Page: cote 157-4, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 17:14:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:08:40 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=18
2026-12-03 17:09:51 UTC  CROP  P01 P01_c01.jpg scan_box=979,254,1134,381 size=700x574
2026-12-03 17:09:51 UTC  CROP  P02 P02_c01.jpg scan_box=544,395,699,466 size=700x321
2026-12-03 17:09:51 UTC  CROP  P03 P03_c01.jpg scan_box=984,398,1103,459 size=700x359
2026-12-03 17:09:52 UTC  CROP  P06 P06_c01.jpg scan_box=240,1154,399,1261 size=700x471 on=G03
2026-12-03 17:09:52 UTC  CROP  P09 P09_c01.jpg scan_box=1390,1544,1632,1645 size=700x292
2026-12-03 17:09:52 UTC  CROP  P10 P10_c01.jpg scan_box=413,1719,574,1809 size=700x391
2026-12-03 17:09:52 UTC  CROP  P11 P11_c01.jpg scan_box=1361,1653,1508,1747 size=700x448
2026-12-03 17:09:52 UTC  CROP  P13 P13_c01.jpg scan_box=932,1759,1236,1866 size=700x246
2026-12-03 17:09:53 UTC  CROP  P14 P14_c01.jpg scan_box=857,2014,1066,2142 size=700x429
2026-12-03 17:09:53 UTC  CROP  P16 P16_c01.jpg scan_box=656,2182,826,2259 size=700x317
2026-12-03 17:09:53 UTC  CROP  P17 P17_c01.jpg scan_box=1159,2200,1359,2340 size=700x490 on=page.jpg
2026-12-03 17:09:53 UTC  CROP  P18 P18_c01.jpg scan_box=1335,2176,1662,2340 size=700x351 on=page.jpg
2026-12-03 17:09:54 UTC  CROP  P19 P19_c01.jpg scan_box=326,1471,642,1782 size=700x689 on=page.jpg
2026-12-03 17:09:54 UTC  CROP  P20 P20_c01.jpg scan_box=1321,1829,1663,2078 size=700x510 on=G04
2026-12-03 17:10:24 UTC  CROP  P19 P19_c02.jpg scan_box=15,1702,446,2312 size=495x700 on=page.jpg
2026-12-03 17:10:24 UTC  CROP  P18 P18_c02.jpg scan_box=1227,2192,1670,2348 size=700x247 on=page.jpg
2026-12-03 17:11:53 UTC  READINGS  places=14 letters=14 seen_sha256=26611dd44d29be78f92deec110cf21f766ac00b9d5a2fb4e222ed4a97880aad7
2026-12-03 17:14:20 UTC  APPLY  places=14 changed=11 page_sha256=ba047cde6b2fc67857b3aa39eb7cd4d9a5e0c7babcb3fae0b638e58a5bad4ef2 answers_sha256=3a828854d7a83bce7163b70ad1f91cbf43cdcef50a69892666488d87460b3377 unknown_commands=0
2026-12-03 17:14:20 UTC  DONE  all conditions hold
```
