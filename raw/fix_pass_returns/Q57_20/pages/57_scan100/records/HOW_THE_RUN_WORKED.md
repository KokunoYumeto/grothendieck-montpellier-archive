# How the run worked: Q57_20_57_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_20_57_100

Page: cote 57, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 14:16:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:09:31 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=22
2026-12-03 14:10:41 UTC  CROP  P01 P01_c01.jpg scan_box=524,39,718,119 size=700x289
2026-12-03 14:10:41 UTC  CROP  P02 P02_c01.jpg scan_box=302,193,650,267 size=700x149
2026-12-03 14:10:41 UTC  CROP  P03 P03_c01.jpg scan_box=499,279,712,337 size=700x191
2026-12-03 14:10:41 UTC  CROP  P03 P03_c02.jpg scan_box=891,278,1173,342 size=700x159
2026-12-03 14:10:42 UTC  CROP  P04 P04_c01.jpg scan_box=503,354,744,425 size=700x206
2026-12-03 14:10:42 UTC  CROP  P04 P04_c02.jpg scan_box=895,347,1211,423 size=700x168
2026-12-03 14:10:42 UTC  CROP  P05 P05_c01.jpg scan_box=354,445,492,537 size=700x467 on=page.jpg
2026-12-03 14:10:42 UTC  CROP  P07 P07_c01.jpg scan_box=404,633,855,707 size=700x115
2026-12-03 14:10:42 UTC  CROP  P07 P07_c02.jpg scan_box=876,624,1186,695 size=700x160
2026-12-03 14:10:43 UTC  CROP  P08 P08_c01.jpg scan_box=765,772,1012,860 size=700x249
2026-12-03 14:10:43 UTC  CROP  P09 P09_c01.jpg scan_box=812,865,1039,936 size=700x219
2026-12-03 14:10:43 UTC  CROP  P10 P10_c01.jpg scan_box=1350,862,1550,911 size=700x172
2026-12-03 14:10:43 UTC  CROP  P11 P11_c01.jpg scan_box=1159,932,1344,989 size=700x216
2026-12-03 14:10:43 UTC  CROP  P12 P12_c01.jpg scan_box=621,1118,875,1223 size=700x289
2026-12-03 14:10:43 UTC  CROP  P12 P12_c02.jpg scan_box=968,1116,1329,1235 size=700x231
2026-12-03 14:10:44 UTC  CROP  P13 P13_c01.jpg scan_box=628,1358,879,1471 size=700x315
2026-12-03 14:10:44 UTC  CROP  P13 P13_c02.jpg scan_box=995,1352,1223,1464 size=700x344
2026-12-03 14:10:44 UTC  CROP  P14 P14_c01.jpg scan_box=1014,1465,1641,1564 size=700x111
2026-12-03 14:10:44 UTC  CROP  P15 P15_c01.jpg scan_box=703,1599,805,1657 size=700x398
2026-12-03 14:10:44 UTC  CROP  P17 P17_c01.jpg scan_box=1468,1728,1610,1773 size=700x222
2026-12-03 14:10:45 UTC  CROP  P18 P18_c01.jpg scan_box=353,1840,525,1897 size=700x232
2026-12-03 14:10:45 UTC  CROP  P19 P19_c01.jpg scan_box=345,1945,570,2000 size=700x171
2026-12-03 14:10:45 UTC  CROP  P22 P22_c01.jpg scan_box=877,2073,1233,2123 size=700x98
2026-12-03 14:12:01 UTC  READINGS  places=18 letters=36 seen_sha256=80f7614ca14ce58eaaff412105c51f3d6a041a9128460955cba90e53d3086dd6
2026-12-03 14:13:25 UTC  CROP  X01 X01_c01.jpg scan_box=889,203,1288,258 size=700x96 on=G01
2026-12-03 14:13:25 UTC  CROP  P06 P06_c01.jpg scan_box=702,542,818,601 size=700x356 on=G02
2026-12-03 14:16:01 UTC  APPLY  places=18 changed=8 page_sha256=1077935a0d877d9f10c20547f8e72f9069f3bcf64211aa9ae469e056fe615ef3 answers_sha256=63aae10ea288d2ed7b5a6c59e3bb8e200e731e538370b013dde90f3f0080d89b unknown_commands=0
2026-12-03 14:16:01 UTC  DONE  all conditions hold
```
