# How the run worked: Q156x1_03_156-1_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_03_156-1_015

Page: cote 156-1, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 15:42:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |

| decided by | places |
|---|---|
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:01 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=10
2026-12-03 15:39:48 UTC  CROP  P03 P03_c01.jpg scan_box=974,274,1234,395 size=700x326
2026-12-03 15:39:48 UTC  CROP  P04 P04_c01.jpg scan_box=712,582,1015,642 size=700x139
2026-12-03 15:39:49 UTC  CROP  P07 P07_c01.jpg scan_box=1343,1129,1654,1304 size=700x394
2026-12-03 15:39:49 UTC  CROP  P08 P08_c01.jpg scan_box=1322,1335,1493,1438 size=700x422
2026-12-03 15:39:49 UTC  CROP  P10 P10_c01.jpg scan_box=801,2246,940,2322 size=700x383
2026-12-03 15:39:49 UTC  CROP  X01 X01_c01.jpg scan_box=1141,763,1257,940 size=459x700 on=G02
2026-12-03 15:40:33 UTC  READINGS  places=5 letters=9 seen_sha256=a6ffbd09f73eb8216d94e83c960ecbeb8201167f59bc2a8cdfa0ea652d9c44d3
2026-12-03 15:41:18 UTC  CROP  P07 P07_c02.jpg scan_box=1545,1135,1646,1194 size=700x409
2026-12-03 15:42:08 UTC  APPLY  places=5 changed=3 page_sha256=df67256b7cac869db854329f025429a91139e2959e3583c3c7f100b4aa4e99de answers_sha256=b074b350eda24194da36c968586f3ecbf2591315d466f6af4a305961024b29cb unknown_commands=0
2026-12-03 15:42:08 UTC  DONE  all conditions hold
```
