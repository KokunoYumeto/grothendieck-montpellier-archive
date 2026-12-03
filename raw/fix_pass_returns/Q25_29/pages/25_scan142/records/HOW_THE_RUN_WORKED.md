# How the run worked: Q25_29_25_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_29_25_142

Page: cote 25, scan 142. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 4 |

| decided by | places |
|---|---|
| SENSE | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:33:37 UTC  PLACES  places=4 pictures=8 his=0 placed_by_map=28
2026-12-03 14:34:23 UTC  CROP  P02 P02_c01.jpg scan_box=1097,270,1261,335 size=700x277
2026-12-03 14:34:23 UTC  CROP  P07 P07_c01.jpg scan_box=481,561,536,627 size=583x700
2026-12-03 14:34:23 UTC  CROP  P09 P09_c01.jpg scan_box=1253,634,1313,694 size=700x700
2026-12-03 14:34:24 UTC  CROP  P11 P11_c01.jpg scan_box=1312,696,1380,760 size=700x659
2026-12-03 14:34:57 UTC  READINGS  places=4 letters=4 seen_sha256=3873c9fc8cb8aa5b53056222efc092b60232b538b18e44d63b4647a241e6f3d7
2026-12-03 14:35:45 UTC  CROP  X01 X01_c01.jpg scan_box=498,142,624,199 size=700x317 on=G01
2026-12-03 14:35:45 UTC  CROP  X02 X02_c01.jpg scan_box=288,996,435,1057 size=700x290 on=G04
2026-12-03 14:35:45 UTC  CROP  P14 P14_c01.jpg scan_box=641,1214,927,1283 size=700x169
2026-12-03 14:35:45 UTC  CROP  P28 P28_c01.jpg scan_box=475,1946,890,2027 size=700x137
2026-12-03 14:37:39 UTC  CROP  X03 X03_c01.jpg scan_box=717,1216,930,1282 size=700x217 on=G05
2026-12-03 14:41:31 UTC  CROP  X04 X04_c01.jpg scan_box=1228,1633,1343,1703 size=700x426 on=G06
2026-12-03 14:44:30 UTC  APPLY  places=4 changed=7 page_sha256=a67d9d28e6abb43c46df7ce15146603b8d76918638cc811c012e480e408edf7c answers_sha256=121c407afac433f2637380cb4304370e5731bee3a74bf3eeea0339f1128432ed unknown_commands=0
2026-12-03 14:44:30 UTC  DONE  all conditions hold
2026-12-03 14:45:31 UTC  DONE  all conditions hold
```
