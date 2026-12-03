# How the run worked: Q157x3_19_157-3_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_19_157-3_096

Page: cote 157-3, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:12:03 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-03 16:13:52 UTC  CROP  P01 P01_c01.jpg scan_box=330,99,446,173 size=700x447
2026-12-03 16:13:52 UTC  CROP  P03 P03_c01.jpg scan_box=939,357,1338,473 size=700x204
2026-12-03 16:13:52 UTC  CROP  P03 P03_c02.jpg scan_box=1328,371,1658,470 size=700x210
2026-12-03 16:13:53 UTC  CROP  P05 P05_c01.jpg scan_box=1004,1045,1099,1101 size=700x413
2026-12-03 16:13:53 UTC  CROP  P06 P06_c01.jpg scan_box=582,1178,759,1263 size=700x336
2026-12-03 16:13:53 UTC  CROP  P08 P08_c01.jpg scan_box=1313,1099,1449,1202 size=700x530
2026-12-03 16:13:53 UTC  CROP  P11 P11_c01.jpg scan_box=311,1506,927,1668 size=700x184
2026-12-03 16:13:53 UTC  CROP  P12 P12_c01.jpg scan_box=419,1640,670,1731 size=700x254
2026-12-03 16:13:53 UTC  CROP  P13 P13_c01.jpg scan_box=463,1688,918,1808 size=700x185 on=G05
2026-12-03 16:13:54 UTC  CROP  P13 P13_c02.jpg scan_box=1048,1597,1639,1734 size=700x162 on=G05
2026-12-03 16:13:54 UTC  CROP  P14 P14_c01.jpg scan_box=688,1949,1023,2070 size=700x253
2026-12-03 16:13:54 UTC  CROP  P14 P14_c02.jpg scan_box=1214,1907,1390,2004 size=700x386
2026-12-03 16:13:54 UTC  CROP  P15 P15_c01.jpg scan_box=1499,1941,1657,2050 size=700x483
2026-12-03 16:13:55 UTC  CROP  P16 P16_c01.jpg scan_box=1494,2069,1628,2163 size=700x491
2026-12-03 16:15:57 UTC  READINGS  places=10 letters=10 seen_sha256=2de11a6b81cc1d4b95e74289a2bfce900eebe2659b47a456f946844a20ef3c3c
2026-12-03 16:16:42 UTC  CROP  P13 P13_c03.jpg scan_box=303,1738,408,1825 size=700x580 on=G04
2026-12-03 16:20:16 UTC  APPLY  places=10 changed=9 page_sha256=39e978757f0dc85fceb5e8bf6bb8837c44cf6541b99cf4fe3ca5629d0950b1ab answers_sha256=d67b51a93e7aef809729b36902c571f18fd369c446bd6dc9f96bc438d79ccac1 unknown_commands=0
2026-12-03 16:20:16 UTC  DONE  all conditions hold
2026-12-03 16:22:12 UTC  APPLY  places=10 changed=9 page_sha256=39e978757f0dc85fceb5e8bf6bb8837c44cf6541b99cf4fe3ca5629d0950b1ab answers_sha256=d67b51a93e7aef809729b36902c571f18fd369c446bd6dc9f96bc438d79ccac1 unknown_commands=0
2026-12-03 16:22:12 UTC  DONE  all conditions hold
2026-12-03 16:23:21 UTC  APPLY  places=10 changed=9 page_sha256=39e978757f0dc85fceb5e8bf6bb8837c44cf6541b99cf4fe3ca5629d0950b1ab answers_sha256=a50a00c78f47c1669bb055875c013b44e0ba1aaeb2399ef91b0689f1bc7a9392 unknown_commands=0
2026-12-03 16:23:21 UTC  DONE  all conditions hold
2026-12-03 16:31:50 UTC  DONE  all conditions hold
```
