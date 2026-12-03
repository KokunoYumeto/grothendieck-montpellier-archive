# How the run worked: Q86_01_86_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_01_86_005

Page: cote 86, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 08:44:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:41:03 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=19
2026-12-03 08:41:51 UTC  CROP  P02 P02_c01.jpg scan_box=643,260,1125,335 size=700x109
2026-12-03 08:41:51 UTC  CROP  P03 P03_c01.jpg scan_box=999,448,1446,528 size=700x125
2026-12-03 08:41:51 UTC  CROP  P04 P04_c01.jpg scan_box=298,605,602,683 size=700x180
2026-12-03 08:41:51 UTC  CROP  P05 P05_c01.jpg scan_box=1385,585,1635,684 size=700x277
2026-12-03 08:41:51 UTC  CROP  P06 P06_c01.jpg scan_box=781,807,952,897 size=700x368
2026-12-03 08:41:52 UTC  CROP  P08 P08_c01.jpg scan_box=743,1216,991,1281 size=700x183
2026-12-03 08:41:52 UTC  CROP  P09 P09_c01.jpg scan_box=350,1487,486,1586 size=700x510
2026-12-03 08:41:52 UTC  CROP  P10 P10_c01.jpg scan_box=774,1453,1119,1547 size=700x191
2026-12-03 08:41:52 UTC  CROP  P11 P11_c01.jpg scan_box=468,1586,655,1664 size=700x292
2026-12-03 08:41:52 UTC  CROP  P13 P13_c01.jpg scan_box=1347,1725,1575,1821 size=700x295
2026-12-03 08:41:52 UTC  CROP  P14 P14_c01.jpg scan_box=352,1916,736,2102 size=700x339
2026-12-03 08:41:53 UTC  CROP  P15 P15_c01.jpg scan_box=1013,1932,1306,2048 size=700x277
2026-12-03 08:41:53 UTC  CROP  P16 P16_c01.jpg scan_box=349,2105,757,2184 size=700x136
2026-12-03 08:41:53 UTC  CROP  P17 P17_c01.jpg scan_box=788,2063,1071,2150 size=700x215
2026-12-03 08:41:53 UTC  CROP  P18 P18_c01.jpg scan_box=1140,2137,1517,2227 size=700x167
2026-12-03 08:41:53 UTC  CROP  P19 P19_c01.jpg scan_box=1475,2241,1602,2309 size=700x375
2026-12-03 08:41:53 UTC  CROP  X01 X01_c01.jpg scan_box=981,1554,1245,1651 size=700x257 on=G05
2026-12-03 08:41:54 UTC  CROP  X02 X02_c01.jpg scan_box=821,2248,1154,2329 size=700x170 on=G06
2026-12-03 08:42:57 UTC  READINGS  places=16 letters=32 seen_sha256=4341e0b5054052f87169c5bec31220c1e19a8189f04e846b6f84111c316e7e89
2026-12-03 08:44:27 UTC  APPLY  places=16 changed=3 page_sha256=3f0fa92b78f20ed167d5ae58cd55a377e5c4ba7a73ac33c79fc8910426f2edb4 answers_sha256=00118499fdcf54d3625d931119e787038ee7f3301ba227c9ce887f34c232733b unknown_commands=0
2026-12-03 08:44:27 UTC  DONE  all conditions hold
```
