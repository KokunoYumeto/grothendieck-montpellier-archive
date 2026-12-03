# How the run worked: Q156x9_15_156-9_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_15_156-9_075

Page: cote 156-9, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 12:13:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:09:13 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=15
2026-12-03 12:09:55 UTC  CROP  P02 P02_c01.jpg scan_box=195,287,337,366 size=700x389
2026-12-03 12:09:55 UTC  CROP  P02 P02_c02.jpg scan_box=472,259,867,354 size=700x168
2026-12-03 12:09:55 UTC  CROP  P02 P02_c03.jpg scan_box=494,362,980,518 size=700x225
2026-12-03 12:09:56 UTC  CROP  P02 P02_c04.jpg scan_box=944,243,1372,343 size=700x164
2026-12-03 12:09:56 UTC  CROP  P05 P05_c01.jpg scan_box=316,826,618,947 size=700x280
2026-12-03 12:09:56 UTC  CROP  P07 P07_c01.jpg scan_box=705,908,1061,1013 size=700x206
2026-12-03 12:09:56 UTC  CROP  P08 P08_c01.jpg scan_box=294,1161,1015,1280 size=700x116 on=G03
2026-12-03 12:09:56 UTC  CROP  P09 P09_c01.jpg scan_box=543,1254,643,1337 size=700x581
2026-12-03 12:09:56 UTC  CROP  P10 P10_c01.jpg scan_box=1022,1306,1350,1407 size=700x216
2026-12-03 12:09:56 UTC  CROP  P13 P13_c01.jpg scan_box=1089,1529,1347,1624 size=700x258
2026-12-03 12:09:57 UTC  CROP  P14 P14_c01.jpg scan_box=1139,1618,1253,1727 size=700x669
2026-12-03 12:10:54 UTC  READINGS  places=9 letters=16 seen_sha256=f6b5f902b26537758cf44aea3c6e8ef1b5ca6535932e066aabb6920b1971c3c9
2026-12-03 12:12:12 UTC  CROP  X01 X01_c01.jpg scan_box=1111,789,1373,891 size=700x273 on=G02
2026-12-03 12:13:03 UTC  APPLY  places=9 changed=5 page_sha256=1c3b0a92feba290593c7640ef7eeb857d5846ba6e39ec51902f0a418bf6a5208 answers_sha256=681f34a5ce8a6af442e559b412b1f5618b896453758ba87a248f17445cb915f8 unknown_commands=0
2026-12-03 12:13:03 UTC  DONE  all conditions hold
```
