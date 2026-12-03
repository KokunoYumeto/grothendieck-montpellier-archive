# How the run worked: Q157x1_31_157-1_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_31_157-1_157

Page: cote 157-1, scan 157. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:23 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=34
2026-12-03 15:17:48 UTC  CROP  P02 P02_c01.jpg scan_box=579,234,659,321 size=644x700
2026-12-03 15:17:48 UTC  CROP  P04 P04_c01.jpg scan_box=818,195,1106,362 size=700x406
2026-12-03 15:17:49 UTC  CROP  P05 P05_c01.jpg scan_box=834,346,959,443 size=700x543
2026-12-03 15:17:50 UTC  CROP  P06 P06_c01.jpg scan_box=1010,311,1138,408 size=700x530
2026-12-03 15:17:50 UTC  CROP  P07 P07_c01.jpg scan_box=1458,325,1665,397 size=700x243
2026-12-03 15:17:51 UTC  CROP  P08 P08_c01.jpg scan_box=642,538,735,656 size=552x700
2026-12-03 15:17:52 UTC  CROP  P10 P10_c01.jpg scan_box=483,727,632,810 size=700x390
2026-12-03 15:17:52 UTC  CROP  P16 P16_c01.jpg scan_box=1080,888,1651,1006 size=700x145
2026-12-03 15:17:53 UTC  CROP  P17 P17_c01.jpg scan_box=428,1036,940,1179 size=700x196
2026-12-03 15:17:54 UTC  CROP  P18 P18_c01.jpg scan_box=227,1197,548,1352 size=700x338
2026-12-03 15:17:55 UTC  CROP  P19 P19_c01.jpg scan_box=1209,1163,1312,1257 size=700x639
2026-12-03 15:17:56 UTC  CROP  P20 P20_c01.jpg scan_box=1300,1205,1664,1319 size=700x219
2026-12-03 15:17:56 UTC  CROP  P22 P22_c01.jpg scan_box=410,1344,1072,1470 size=700x133
2026-12-03 15:17:57 UTC  CROP  P23 P23_c01.jpg scan_box=1008,1334,1314,1515 size=700x414
2026-12-03 15:17:57 UTC  CROP  P26 P26_c01.jpg scan_box=960,1545,1616,1680 size=700x144
2026-12-03 15:17:58 UTC  CROP  P28 P28_c01.jpg scan_box=203,1634,708,1827 size=700x268
2026-12-03 15:17:59 UTC  CROP  P34 P34_c01.jpg scan_box=1268,2242,1650,2350 size=700x198
2026-12-03 15:17:59 UTC  CROP  P36 P36_c01.jpg scan_box=30,1378,389,1730 size=700x686 on=G02
2026-12-03 15:19:14 UTC  CROP  P23 P23_c02.jpg scan_box=267,1547,639,1720 size=700x326 on=G02
2026-12-03 15:19:14 UTC  CROP  P34 P34_c02.jpg scan_box=1268,2183,1400,2288 size=700x557 on=G02
2026-12-03 15:21:16 UTC  READINGS  places=18 letters=18 seen_sha256=2a791ee46ffc369ae7615d740033febe9b3e3eea0a94a237a55d370a12a91a32
2026-12-03 15:23:49 UTC  CROP  X01 X01_c01.jpg scan_box=978,1354,1299,1487 size=700x290 on=G02
2026-12-03 15:28:06 UTC  APPLY  places=18 changed=11 page_sha256=0f59a3d3b359bf9492985c51be818c0f49750483086574e453884d5ac0db776d answers_sha256=44631a39d5720947bf7f7ed1c8e037ea2ee9862c1d9be923f9a92f8965cd1d52 unknown_commands=0
2026-12-03 15:28:07 UTC  DONE  all conditions hold
```
