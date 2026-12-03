# How the run worked: Q57_10_57_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_10_57_072

Page: cote 57, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 14:55:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:51:32 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=16
2026-12-03 14:52:15 UTC  CROP  P01 P01_c01.jpg scan_box=1124,98,1251,180 size=700x452
2026-12-03 14:52:15 UTC  CROP  P02 P02_c01.jpg scan_box=721,188,928,267 size=700x267
2026-12-03 14:52:15 UTC  CROP  P09 P09_c01.jpg scan_box=366,957,508,1036 size=700x389
2026-12-03 14:52:15 UTC  CROP  P11 P11_c01.jpg scan_box=876,1133,1049,1200 size=700x271
2026-12-03 14:52:15 UTC  CROP  P12 P12_c01.jpg scan_box=242,1509,403,1594 size=700x370
2026-12-03 14:52:16 UTC  CROP  P13 P13_c01.jpg scan_box=466,1512,600,1589 size=700x402
2026-12-03 14:52:16 UTC  CROP  P16 P16_c01.jpg scan_box=359,1610,534,1696 size=700x344
2026-12-03 14:53:15 UTC  READINGS  places=10 letters=20 seen_sha256=2ba3934e35f5b69d4063cc2e97bef74a7bc77bd57dc614c998398267c3ad4b8c
2026-12-03 14:54:07 UTC  CROP  P14 P14_c01.jpg scan_box=703,1493,817,1581 size=700x540
2026-12-03 14:54:07 UTC  CROP  P15 P15_c01.jpg scan_box=926,1488,1089,1564 size=700x326
2026-12-03 14:54:28 UTC  CROP  P14 P14_c02.jpg scan_box=603,766,774,911 size=700x594 on=page.jpg
2026-12-03 14:54:40 UTC  CROP  P14 P14_c03.jpg scan_box=588,660,778,767 size=700x394 on=page.jpg
2026-12-03 14:54:54 UTC  CROP  P14 P14_c04.jpg scan_box=759,660,1017,767 size=700x290 on=page.jpg
2026-12-03 14:55:51 UTC  APPLY  places=10 changed=6 page_sha256=2d7d2ab0ce9b0bb718d1d1f2075309fe81c280dc5b22a754fd61081e0c718f4a answers_sha256=650ea1a595dd11cff5067b1730ecdeb2f36c4d78232a2a33c085738f15a2d9d3 unknown_commands=0
2026-12-03 14:55:51 UTC  DONE  all conditions hold
```
