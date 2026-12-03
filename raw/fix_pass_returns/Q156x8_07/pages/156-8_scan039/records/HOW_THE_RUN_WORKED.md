# How the run worked: Q156x8_07_156-8_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_07_156-8_039

Page: cote 156-8, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 13:30:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:25:45 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=21
2026-12-03 13:26:37 UTC  CROP  P01 P01_c01.jpg scan_box=493,130,1205,203 size=700x72
2026-12-03 13:26:37 UTC  CROP  P02 P02_c01.jpg scan_box=1075,192,1337,280 size=700x235
2026-12-03 13:26:37 UTC  CROP  P02 P02_c02.jpg scan_box=648,298,1087,404 size=700x169
2026-12-03 13:26:37 UTC  CROP  P03 P03_c01.jpg scan_box=313,370,600,434 size=700x156
2026-12-03 13:26:37 UTC  CROP  P04 P04_c01.jpg scan_box=326,444,591,575 size=700x346
2026-12-03 13:26:37 UTC  CROP  P05 P05_c01.jpg scan_box=559,544,720,612 size=700x296
2026-12-03 13:26:37 UTC  CROP  P06 P06_c01.jpg scan_box=824,613,1585,726 size=700x104
2026-12-03 13:26:38 UTC  CROP  P07 P07_c01.jpg scan_box=817,683,1634,766 size=700x71
2026-12-03 13:26:38 UTC  CROP  P08 P08_c01.jpg scan_box=897,745,1126,836 size=700x278
2026-12-03 13:26:38 UTC  CROP  P09 P09_c01.jpg scan_box=1179,722,1414,815 size=700x277
2026-12-03 13:26:38 UTC  CROP  P10 P10_c01.jpg scan_box=646,840,1004,964 size=700x242
2026-12-03 13:26:38 UTC  CROP  P11 P11_c01.jpg scan_box=1437,1130,1537,1212 size=700x574
2026-12-03 13:26:38 UTC  CROP  P12 P12_c01.jpg scan_box=336,1280,921,1404 size=700x148
2026-12-03 13:26:39 UTC  CROP  P13 P13_c01.jpg scan_box=328,1402,496,1470 size=700x283
2026-12-03 13:26:39 UTC  CROP  P14 P14_c01.jpg scan_box=332,1564,438,1667 size=700x680
2026-12-03 13:26:39 UTC  CROP  P15 P15_c01.jpg scan_box=769,1624,942,1742 size=700x477
2026-12-03 13:26:39 UTC  CROP  P16 P16_c01.jpg scan_box=1103,1598,1282,1715 size=700x458
2026-12-03 13:26:39 UTC  CROP  P17 P17_c01.jpg scan_box=1150,1696,1442,1788 size=700x221
2026-12-03 13:26:39 UTC  CROP  P19 P19_c01.jpg scan_box=1048,1814,1158,1921 size=700x681
2026-12-03 13:26:40 UTC  CROP  P20 P20_c01.jpg scan_box=516,1945,615,2034 size=700x629
2026-12-03 13:26:40 UTC  CROP  P21 P21_c01.jpg scan_box=673,1935,1062,2033 size=700x176
2026-12-03 13:27:35 UTC  CROP  P02 P02_c03.jpg scan_box=572,220,842,305 size=700x220
2026-12-03 13:27:35 UTC  CROP  P10 P10_c02.jpg scan_box=87,927,265,1075 size=700x582
2026-12-03 13:28:05 UTC  READINGS  places=20 letters=40 seen_sha256=129a457aa4432beba6501d7ba2ad8d3afb6b469342bb3fe1f4f894636369eed8
2026-12-03 13:30:10 UTC  APPLY  places=20 changed=5 page_sha256=0ae7b8c053452d59738a7f1fba76348e8f3a0b8046feba030d55ceb262181269 answers_sha256=884b06224c40ea36a5b0a8e6c79831994b7451df1008afac3d07b5ee3437a27f unknown_commands=0
2026-12-03 13:30:10 UTC  DONE  all conditions hold
2026-12-03 13:30:45 UTC  DONE  all conditions hold
```
