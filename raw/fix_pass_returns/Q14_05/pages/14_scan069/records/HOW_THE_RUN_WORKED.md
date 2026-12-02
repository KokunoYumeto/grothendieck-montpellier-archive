# How the run worked: Q14_05_14_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_05_14_069

Page: cote 14, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:23 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=20
2026-12-02 12:40:43 UTC  CROP  P01 P01_c01.jpg scan_box=211,30,466,96 size=700x181
2026-12-02 12:40:43 UTC  CROP  P02 P02_c01.jpg scan_box=599,29,687,89 size=700x477
2026-12-02 12:40:44 UTC  CROP  P03 P03_c01.jpg scan_box=747,80,1229,144 size=700x93
2026-12-02 12:40:44 UTC  CROP  P04 P04_c01.jpg scan_box=385,138,601,222 size=700x272
2026-12-02 12:40:44 UTC  CROP  P07 P07_c01.jpg scan_box=542,751,807,857 size=700x280
2026-12-02 12:40:44 UTC  CROP  P07 P07_c02.jpg scan_box=1190,741,1399,859 size=700x395
2026-12-02 12:40:45 UTC  CROP  P07 P07_c03.jpg scan_box=935,839,1057,911 size=700x413
2026-12-02 12:40:45 UTC  CROP  P08 P08_c01.jpg scan_box=232,984,355,1064 size=700x455 on=G03
2026-12-02 12:40:45 UTC  CROP  P11 P11_c01.jpg scan_box=909,1259,1040,1366 size=700x572
2026-12-02 12:40:45 UTC  CROP  P12 P12_c01.jpg scan_box=1161,1275,1274,1365 size=700x558
2026-12-02 12:40:46 UTC  CROP  P13 P13_c01.jpg scan_box=523,1380,640,1454 size=700x443
2026-12-02 12:40:46 UTC  CROP  P14 P14_c01.jpg scan_box=1215,1373,1402,1459 size=700x322
2026-12-02 12:40:46 UTC  CROP  P15 P15_c01.jpg scan_box=274,1459,766,1573 size=700x162 on=G04
2026-12-02 12:40:46 UTC  CROP  P16 P16_c01.jpg scan_box=1118,1482,1228,1578 size=700x611
2026-12-02 12:40:47 UTC  CROP  P17 P17_c01.jpg scan_box=557,1595,628,1649 size=700x532
2026-12-02 12:42:21 UTC  READINGS  places=14 letters=27 seen_sha256=883720fb23c053e7711e167c32589b4e2cc3503f34b1293d73d65259ec7ec4d9
2026-12-02 12:44:12 UTC  CROP  X01 X01_c01.jpg scan_box=709,1176,777,1254 size=610x700 on=G03
2026-12-02 12:45:31 UTC  APPLY  places=14 changed=6 page_sha256=9cc0b04be343454c8eaef3d282a66532c4bb0cc1be3ee5feb1850f5cfad7d9a2 answers_sha256=a0a8550cf53d9bf051ea8f850bc4a9da44a97566aff0ab4769b5061e1c201104 unknown_commands=0
2026-12-02 12:45:31 UTC  DONE  all conditions hold
2026-12-02 12:56:04 UTC  DONE  all conditions hold
```
