# How the run worked: Q1c_67_1_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1c_67_1_110

Page: cote 1, scan 110. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:03 UTC  PLACES  places=14 pictures=3 his=1 placed_by_map=16
2026-12-03 15:13:19 UTC  CROP  P01 P01_c01.jpg scan_box=587,87,655,127 size=700x412
2026-12-03 15:13:19 UTC  CROP  P02 P02_c01.jpg scan_box=710,46,840,122 size=700x409
2026-12-03 15:13:19 UTC  CROP  P03 P03_c01.jpg scan_box=683,119,777,213 size=700x700
2026-12-03 15:13:19 UTC  CROP  P03 P03_c02.jpg scan_box=878,136,944,219 size=557x700
2026-12-03 15:13:20 UTC  CROP  P04 P04_c01.jpg scan_box=385,198,481,294 size=700x700 on=page.jpg
2026-12-03 15:13:20 UTC  CROP  P05 P05_c01.jpg scan_box=1417,532,1604,592 size=700x225
2026-12-03 15:13:20 UTC  CROP  P06 P06_c01.jpg scan_box=390,590,513,654 size=700x364
2026-12-03 15:13:20 UTC  CROP  P07 P07_c01.jpg scan_box=1288,584,1573,672 size=700x216
2026-12-03 15:13:21 UTC  CROP  P08 P08_c01.jpg scan_box=1123,638,1435,703 size=700x146
2026-12-03 15:13:21 UTC  CROP  P09 P09_c01.jpg scan_box=1399,690,1498,759 size=700x488
2026-12-03 15:13:21 UTC  CROP  P10 P10_c01.jpg scan_box=493,758,634,825 size=700x333
2026-12-03 15:13:21 UTC  CROP  P11 P11_c01.jpg scan_box=693,761,804,823 size=700x391
2026-12-03 15:13:22 UTC  CROP  P12 P12_c01.jpg scan_box=1148,750,1289,820 size=700x348
2026-12-03 15:13:22 UTC  CROP  P13 P13_c01.jpg scan_box=680,897,769,988 size=685x700
2026-12-03 15:13:22 UTC  CROP  P16 P16_c01.jpg scan_box=404,1097,629,1168 size=700x221
2026-12-03 15:16:16 UTC  READINGS  places=14 letters=28 seen_sha256=ac574aa9e3c68a9ed57339e2e42ff162209759e7cee47896e680da88b3d6ea80
2026-12-03 15:20:36 UTC  CROP  X01 X01_c01.jpg scan_box=1522,1109,1618,1205 size=700x700 on=page.jpg
2026-12-03 15:25:06 UTC  APPLY  places=14 changed=1 page_sha256=1520b37e8f430293261e438c8a9f9461174b5693ca706baf177b9aa80ee72438 answers_sha256=ec3f10c91cb87062ee9f63cb250c06530f6c6b25210ea7377dde49cf8739718f unknown_commands=0
2026-12-03 15:25:06 UTC  DONE  all conditions hold
2026-12-03 15:25:33 UTC  DONE  all conditions hold
```
