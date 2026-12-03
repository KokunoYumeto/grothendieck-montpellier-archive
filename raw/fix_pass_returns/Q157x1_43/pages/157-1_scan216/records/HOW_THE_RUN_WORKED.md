# How the run worked: Q157x1_43_157-1_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_43_157-1_216

Page: cote 157-1, scan 216. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:59 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=21
2026-12-03 15:47:11 UTC  CROP  P01 P01_c01.jpg scan_box=715,25,793,96 size=700x637
2026-12-03 15:47:11 UTC  CROP  P04 P04_c01.jpg scan_box=545,275,727,369 size=700x362
2026-12-03 15:47:11 UTC  CROP  P04 P04_c02.jpg scan_box=563,364,748,457 size=700x352
2026-12-03 15:47:12 UTC  CROP  P09 P09_c01.jpg scan_box=655,999,721,1070 size=651x700
2026-12-03 15:47:12 UTC  CROP  P10 P10_c01.jpg scan_box=1379,953,1506,1020 size=700x369
2026-12-03 15:47:12 UTC  CROP  P11 P11_c01.jpg scan_box=569,1585,809,1683 size=700x286
2026-12-03 15:47:13 UTC  CROP  P11 P11_c02.jpg scan_box=897,1552,1142,1667 size=700x329
2026-12-03 15:47:13 UTC  CROP  P12 P12_c01.jpg scan_box=568,1675,721,1763 size=700x403
2026-12-03 15:47:13 UTC  CROP  P13 P13_c01.jpg scan_box=725,1737,819,1826 size=700x663
2026-12-03 15:47:13 UTC  CROP  P13 P13_c02.jpg scan_box=998,1705,1217,1799 size=700x300
2026-12-03 15:47:14 UTC  CROP  P14 P14_c01.jpg scan_box=1437,1785,1653,1881 size=700x311
2026-12-03 15:47:14 UTC  CROP  P15 P15_c01.jpg scan_box=607,2064,898,2162 size=700x236
2026-12-03 15:47:14 UTC  CROP  P17 P17_c01.jpg scan_box=1213,2100,1323,2186 size=700x547
2026-12-03 15:47:14 UTC  CROP  P19 P19_c01.jpg scan_box=1424,2103,1521,2198 size=700x686
2026-12-03 15:47:15 UTC  CROP  P20 P20_c01.jpg scan_box=898,2203,1022,2267 size=700x361
2026-12-03 15:47:15 UTC  CROP  P21 P21_c01.jpg scan_box=614,2273,1149,2347 size=700x97
2026-12-03 15:48:02 UTC  CROP  P15 P15_c02.jpg scan_box=262,2106,427,2183 size=700x327
2026-12-03 15:48:46 UTC  READINGS  places=13 letters=13 seen_sha256=6f8ea174adabfdbd0ec666a8c15b22e90f651bc761b55f1abc56c8b58c586d5d
2026-12-03 15:50:09 UTC  CROP  X01 X01_c01.jpg scan_box=265,751,429,837 size=700x367 on=G02
2026-12-03 15:52:27 UTC  APPLY  places=13 changed=10 page_sha256=bdc5e1a8fd49f26e565ff13c7e45296442e0f826b7775f72cd34cfccff8cce7b answers_sha256=b45c2ea8b009ca25e92fb7f4b9bd3f03e273199cfcf70b5ddc6d6fa83d3b4353 unknown_commands=0
2026-12-03 15:52:27 UTC  DONE  all conditions hold
2026-12-03 16:00:49 UTC  APPLY  places=13 changed=10 page_sha256=541d93a8a0964fb243acbf0b854f7cedfeab97453576583256f336dd314ccc36 answers_sha256=2f1b6970c4c0350c0ab227d2ccc8cc82ba5b624913d97d639c3748140e61bfd7 unknown_commands=0
2026-12-03 16:00:49 UTC  DONE  all conditions hold
```
