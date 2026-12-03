# How the run worked: Q25_25_25_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_25_25_116

Page: cote 25, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:32:21 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=23
2026-12-03 18:32:58 UTC  CROP  P01 P01_c01.jpg scan_box=1501,44,1661,131 size=700x381
2026-12-03 18:32:58 UTC  CROP  P11 P11_c01.jpg scan_box=1002,618,1057,666 size=700x611
2026-12-03 18:32:59 UTC  CROP  P17 P17_c01.jpg scan_box=672,1541,788,1582 size=700x247
2026-12-03 18:32:59 UTC  CROP  P19 P19_c01.jpg scan_box=1282,1615,1369,1660 size=700x362
2026-12-03 18:32:59 UTC  CROP  P22 P22_c01.jpg scan_box=703,1820,902,1874 size=700x190
2026-12-03 18:33:29 UTC  READINGS  places=5 letters=5 seen_sha256=baa341c3829cb41ffa58456f5fb3678b31c6a15ea3b63bf3f122c08c7e774a24
2026-12-03 18:34:16 UTC  CROP  P19 P19_c02.jpg scan_box=602,1638,1402,1700 size=700x54
2026-12-03 18:34:16 UTC  CROP  X01 X01_c01.jpg scan_box=869,128,1378,211 size=700x114 on=G01
2026-12-03 18:34:17 UTC  CROP  X02 X02_c01.jpg scan_box=1430,1470,1657,1546 size=700x234 on=G04
2026-12-03 18:34:53 UTC  CROP  X03 X03_c01.jpg scan_box=805,1631,1397,1696 size=700x77 on=G04
2026-12-03 18:35:37 UTC  APPLY  places=5 changed=6 page_sha256=fdb156f481ff45d78a9c917b4d3ff1bb841a6894206d94d47d23e8776eca39d2 answers_sha256=f21b26fa792138f437feda82a3bf39f8b8a020a2316da1ee99f20b2f7dc4c5a2 unknown_commands=0
2026-12-03 18:35:37 UTC  DONE  all conditions hold
2026-12-03 18:36:25 UTC  APPLY  places=5 changed=6 page_sha256=9f52e090f42dcdac4eac0f0e46d450da3519d422caa1e1111f9d38db07491fc9 answers_sha256=f21b26fa792138f437feda82a3bf39f8b8a020a2316da1ee99f20b2f7dc4c5a2 unknown_commands=0
2026-12-03 18:36:26 UTC  DONE  all conditions hold
```
