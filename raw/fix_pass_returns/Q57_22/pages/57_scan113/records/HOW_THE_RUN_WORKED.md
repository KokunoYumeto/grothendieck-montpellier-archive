# How the run worked: Q57_22_57_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_22_57_113

Page: cote 57, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:16 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=23
2026-12-03 15:30:48 UTC  CROP  P02 P02_c01.jpg scan_box=1234,80,1562,187 size=700x228 on=page.jpg
2026-12-03 15:30:48 UTC  CROP  P03 P03_c01.jpg scan_box=1050,224,1146,285 size=700x445
2026-12-03 15:30:48 UTC  CROP  P05 P05_c01.jpg scan_box=1165,471,1288,533 size=700x353
2026-12-03 15:30:49 UTC  CROP  P06 P06_c01.jpg scan_box=365,567,643,667 size=700x252
2026-12-03 15:30:49 UTC  CROP  P07 P07_c01.jpg scan_box=408,967,625,1061 size=700x303
2026-12-03 15:30:49 UTC  CROP  P08 P08_c01.jpg scan_box=1014,1124,1391,1248 size=700x230
2026-12-03 15:30:49 UTC  CROP  P12 P12_c01.jpg scan_box=408,1423,605,1509 size=700x306
2026-12-03 15:30:50 UTC  CROP  P14 P14_c01.jpg scan_box=735,1664,834,1734 size=700x495
2026-12-03 15:30:50 UTC  CROP  P15 P15_c01.jpg scan_box=999,1659,1104,1733 size=700x493
2026-12-03 15:30:50 UTC  CROP  P16 P16_c01.jpg scan_box=415,1746,705,1876 size=700x314 on=page.jpg
2026-12-03 15:30:50 UTC  CROP  P20 P20_c01.jpg scan_box=657,1968,740,2038 size=700x590
2026-12-03 15:30:51 UTC  CROP  P23 P23_c01.jpg scan_box=1370,2023,1663,2104 size=700x194
2026-12-03 15:30:51 UTC  CROP  P01 P01_c01.jpg scan_box=599,67,703,164 size=700x653
2026-12-03 15:30:51 UTC  CROP  P04 P04_c01.jpg scan_box=437,320,741,424 size=700x239
2026-12-03 15:31:46 UTC  CROP  P22 P22_c01.jpg scan_box=834,2047,984,2106 size=700x275
2026-12-03 15:32:04 UTC  READINGS  places=15 letters=30 seen_sha256=d74f38759712fbb1c644f9ef0a7a65dc7da5730d4558933b665b0dded0f899f4
2026-12-03 15:33:44 UTC  CROP  P05 P05_c02.jpg scan_box=1165,361,1418,540 size=700x495
2026-12-03 15:34:58 UTC  APPLY  places=15 changed=5 page_sha256=fe8c0eae407d8e4eeb64136ea0b8f8572236c07875bf7f61b9e4273796c8acbb answers_sha256=3c633f27582bbc252d2e9e8b4012f3ef1585aa39fd46d7abaa5d3581eec09910 unknown_commands=0
2026-12-03 15:34:58 UTC  DONE  all conditions hold
```
