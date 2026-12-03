# How the run worked: Q157x2_13_157-2_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_13_157-2_065

Page: cote 157-2, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 18:26:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:22:16 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-03 18:23:11 UTC  CROP  P01 P01_c01.jpg scan_box=395,207,697,315 size=700x250
2026-12-03 18:23:11 UTC  CROP  P04 P04_c01.jpg scan_box=693,495,869,590 size=700x378
2026-12-03 18:23:11 UTC  CROP  P07 P07_c01.jpg scan_box=491,1029,604,1120 size=700x564
2026-12-03 18:23:12 UTC  CROP  P08 P08_c01.jpg scan_box=1199,1273,1508,1362 size=700x202
2026-12-03 18:23:12 UTC  CROP  P11 P11_c01.jpg scan_box=293,1630,474,1717 size=700x336
2026-12-03 18:23:13 UTC  CROP  P12 P12_c01.jpg scan_box=445,1742,913,1860 size=700x176
2026-12-03 18:23:13 UTC  CROP  P12 P12_c02.jpg scan_box=1046,1718,1597,1834 size=700x147
2026-12-03 18:23:13 UTC  CROP  P14 P14_c01.jpg scan_box=651,2068,867,2173 size=700x340
2026-12-03 18:23:14 UTC  CROP  P14 P14_c02.jpg scan_box=1256,2049,1533,2149 size=700x253
2026-12-03 18:23:14 UTC  CROP  P15 P15_c01.jpg scan_box=529,2235,835,2325 size=700x206
2026-12-03 18:23:15 UTC  CROP  P15 P15_c02.jpg scan_box=933,2222,1196,2311 size=700x237
2026-12-03 18:23:15 UTC  CROP  X01 X01_c01.jpg scan_box=981,1282,1089,1350 size=700x441 on=G03
2026-12-03 18:24:01 UTC  READINGS  places=8 letters=8 seen_sha256=ce38f8c7eca7660abcfbd8e632eee6e207c89c17868884f9fe630edc7e57130a
2026-12-03 18:25:22 UTC  CROP  X02 X02_c01.jpg scan_box=1384,1433,1640,1599 size=700x454 on=G03
2026-12-03 18:26:25 UTC  APPLY  places=8 changed=7 page_sha256=f862789ecd0f3765150f714e4a4686027c3e2df89b84fb60643024b993452052 answers_sha256=039054b592d8401e4e8f2c167efe90050d0b543b305000e6a9ebb3cb105a267a unknown_commands=0
2026-12-03 18:26:26 UTC  DONE  all conditions hold
```
