# How the run worked: Q156x4s_01_156-4_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_01_156-4_008

Page: cote 156-4, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:13 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=16
2026-12-02 15:49:55 UTC  CROP  P02 P02_c01.jpg scan_box=1436,293,1673,443 size=700x443
2026-12-02 15:49:55 UTC  CROP  P03 P03_c01.jpg scan_box=992,420,1117,509 size=700x498
2026-12-02 15:49:55 UTC  CROP  P04 P04_c01.jpg scan_box=270,539,448,637 size=700x385
2026-12-02 15:49:55 UTC  CROP  P05 P05_c01.jpg scan_box=557,518,861,623 size=700x242
2026-12-02 15:49:56 UTC  CROP  P06 P06_c01.jpg scan_box=936,518,1224,625 size=700x260
2026-12-02 15:49:56 UTC  CROP  P07 P07_c01.jpg scan_box=1298,512,1382,604 size=639x700
2026-12-02 15:49:56 UTC  CROP  P08 P08_c01.jpg scan_box=1445,516,1539,599 size=700x618
2026-12-02 15:49:56 UTC  CROP  P10 P10_c01.jpg scan_box=390,1103,919,1260 size=700x208
2026-12-02 15:49:56 UTC  CROP  P10 P10_c02.jpg scan_box=1056,1087,1673,1285 size=700x225
2026-12-02 15:50:16 UTC  CROP  P11 P11_c01.jpg scan_box=667,1298,781,1399 size=700x620
2026-12-02 15:50:16 UTC  CROP  P12 P12_c01.jpg scan_box=791,1292,968,1400 size=700x427
2026-12-02 15:50:16 UTC  CROP  P13 P13_c01.jpg scan_box=746,1400,1002,1508 size=700x295
2026-12-02 15:50:16 UTC  CROP  P14 P14_c01.jpg scan_box=1321,1477,1652,1579 size=700x216
2026-12-02 15:50:17 UTC  CROP  P15 P15_c01.jpg scan_box=467,1600,545,1674 size=700x664
2026-12-02 15:50:17 UTC  CROP  P16 P16_c01.jpg scan_box=612,1594,714,1668 size=700x508
2026-12-02 15:50:17 UTC  CROP  P10 P10_c03.jpg scan_box=708,1193,1257,1293 size=700x128
2026-12-02 15:51:13 UTC  READINGS  places=14 letters=26 seen_sha256=0250a639712fd821661892293f08243ffc226c21beaaee3049ef39111f09f82c
2026-12-02 15:51:55 UTC  CROP  X01 X01_c01.jpg scan_box=239,1807,834,1959 size=700x179 on=page.jpg
2026-12-02 15:51:56 UTC  CROP  X02 X02_c01.jpg scan_box=1057,1986,1644,2155 size=700x202 on=page.jpg
2026-12-02 15:53:32 UTC  APPLY  places=14 changed=7 page_sha256=74efba3afcf86fdc488e969655a29d62066a7128c5e9031238aece1c35399b09 answers_sha256=85d279bbd67a4bb4919fe70061236951d7e8ac0f47920f3042da8ec16c567a13 unknown_commands=0
2026-12-02 15:53:32 UTC  DONE  all conditions hold
```
