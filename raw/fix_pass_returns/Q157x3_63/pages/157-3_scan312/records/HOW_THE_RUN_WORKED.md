# How the run worked: Q157x3_63_157-3_312

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_63_157-3_312

Page: cote 157-3, scan 312. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:59 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=12
2026-12-03 18:11:29 UTC  CROP  P01 P01_c01.jpg scan_box=1221,75,1560,175 size=700x206
2026-12-03 18:11:29 UTC  CROP  P02 P02_c01.jpg scan_box=384,499,763,582 size=700x153
2026-12-03 18:11:29 UTC  CROP  P03 P03_c01.jpg scan_box=496,532,1159,678 size=700x154
2026-12-03 18:11:29 UTC  CROP  P04 P04_c01.jpg scan_box=1344,832,1538,900 size=700x245
2026-12-03 18:11:30 UTC  CROP  P05 P05_c01.jpg scan_box=361,1162,767,1357 size=700x336
2026-12-03 18:11:30 UTC  CROP  P07 P07_c01.jpg scan_box=516,1433,758,1529 size=700x278
2026-12-03 18:11:30 UTC  CROP  P08 P08_c01.jpg scan_box=782,1526,1104,1746 size=700x478 on=G04
2026-12-03 18:11:30 UTC  CROP  P10 P10_c01.jpg scan_box=306,2090,417,2157 size=700x423 on=G04
2026-12-03 18:11:30 UTC  CROP  P11 P11_c01.jpg scan_box=562,1977,880,2121 size=700x317 on=G04
2026-12-03 18:11:31 UTC  CROP  P11 P11_c02.jpg scan_box=923,1976,1285,2111 size=700x261 on=G04
2026-12-03 18:11:31 UTC  CROP  P12 P12_c01.jpg scan_box=597,2197,762,2283 size=700x365 on=G04
2026-12-03 18:11:31 UTC  CROP  X01 X01_c01.jpg scan_box=1058,1120,1304,1284 size=700x467 on=G03
2026-12-03 18:12:49 UTC  READINGS  places=10 letters=10 seen_sha256=36a89d7e6201d83cbbebedf24e7f3e8a16648dea1cb6c07ed78337e97752c653
2026-12-03 18:13:55 UTC  CROP  P08 P08_c02.jpg scan_box=1163,1584,1446,1690 size=700x262 on=G04
2026-12-03 18:15:25 UTC  APPLY  places=10 changed=11 page_sha256=45436a5401c1669512d1141310ae3d1106f82dbae2eaa557f4ed5fc687cdf08a answers_sha256=637feae42f256a6b190429963a86cddf54ba6e4a2d451f5c5300eb6c4fe771a2 unknown_commands=0
2026-12-03 18:15:25 UTC  DONE  all conditions hold
```
