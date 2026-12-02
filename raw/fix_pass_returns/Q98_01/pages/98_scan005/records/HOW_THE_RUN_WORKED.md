# How the run worked: Q98_01_98_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_01_98_005

Page: cote 98, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 10:11:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:32:41 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=13
2026-12-02 09:33:41 UTC  CROP  P01 P01_c01.jpg scan_box=225,171,313,424 size=243x700 on=page.jpg
2026-12-02 09:33:41 UTC  CROP  P02 P02_c01.jpg scan_box=347,206,428,428 size=255x700 on=page.jpg
2026-12-02 09:33:41 UTC  CROP  P03 P03_c01.jpg scan_box=428,365,537,417 size=700x334
2026-12-02 09:33:41 UTC  CROP  P04 P04_c01.jpg scan_box=279,477,633,570 size=700x184
2026-12-02 09:33:41 UTC  CROP  P04 P04_c02.jpg scan_box=643,479,899,550 size=700x194
2026-12-02 09:33:42 UTC  CROP  P05 P05_c01.jpg scan_box=47,565,298,640 size=700x209
2026-12-02 09:33:42 UTC  CROP  P05 P05_c02.jpg scan_box=132,739,437,819 size=700x184
2026-12-02 09:33:42 UTC  CROP  P06 P06_c01.jpg scan_box=1188,652,1353,767 size=700x488 on=page.jpg
2026-12-02 09:33:42 UTC  CROP  P07 P07_c01.jpg scan_box=1199,664,1334,760 size=700x498 on=page.jpg
2026-12-02 09:33:42 UTC  CROP  P08 P08_c01.jpg scan_box=129,963,542,1055 size=700x156
2026-12-02 09:33:42 UTC  CROP  P09 P09_c01.jpg scan_box=863,818,1110,917 size=700x281
2026-12-02 09:33:42 UTC  CROP  P11 P11_c01.jpg scan_box=765,1206,936,1306 size=700x409
2026-12-02 09:34:39 UTC  CROP  P12 P12_c01.jpg scan_box=1013,1276,1204,1380 size=700x381 on=G02
2026-12-02 09:34:39 UTC  CROP  P12 P12_c02.jpg scan_box=1215,1282,1564,1360 size=700x156 on=G02
2026-12-02 09:34:40 UTC  CROP  P13 P13_c01.jpg scan_box=663,1394,756,1484 size=700x677 on=G02
2026-12-02 09:34:40 UTC  CROP  P13 P13_c02.jpg scan_box=534,1472,926,1597 size=700x223
2026-12-02 09:34:40 UTC  CROP  P13 P13_c03.jpg scan_box=704,1685,982,1789 size=700x262
2026-12-02 09:34:40 UTC  CROP  P14 P14_c01.jpg scan_box=1073,1552,1349,1678 size=700x320
2026-12-02 09:34:40 UTC  CROP  P14 P14_c02.jpg scan_box=1358,1541,1662,1653 size=700x258
2026-12-02 09:34:40 UTC  CROP  P15 P15_c01.jpg scan_box=163,1717,484,1911 size=700x423
2026-12-02 09:34:40 UTC  CROP  P15 P15_c02.jpg scan_box=409,2058,520,2121 size=700x397
2026-12-02 09:35:32 UTC  READINGS  places=14 letters=27 seen_sha256=ce9f62ec44554d0d051e1da3658c1b474399319b988413789be177ca5a82f324
2026-12-02 09:38:04 UTC  APPLY  places=14 changed=9 page_sha256=eef233b1d89645f106d1f9c1171eed6a6e96517620f2acc3c429e32dcbb86091 answers_sha256=c34030fc515763c1a61016d423def76d15c8062ae0d61bf234e3844178128c5a unknown_commands=0
2026-12-02 09:38:04 UTC  DONE  all conditions hold
2026-12-02 10:08:13 UTC  APPLY  places=14 changed=9 page_sha256=eef233b1d89645f106d1f9c1171eed6a6e96517620f2acc3c429e32dcbb86091 answers_sha256=c34030fc515763c1a61016d423def76d15c8062ae0d61bf234e3844178128c5a unknown_commands=0
2026-12-02 10:08:13 UTC  DONE  all conditions hold
2026-12-02 10:10:00 UTC  APPLY  places=14 changed=9 page_sha256=eef233b1d89645f106d1f9c1171eed6a6e96517620f2acc3c429e32dcbb86091 answers_sha256=b481a10aabd666c44203b779526e1a3d8f9c13ba94cda4a3d069f9ebf0f90022 unknown_commands=0
2026-12-02 10:10:00 UTC  DONE  all conditions hold
2026-12-02 10:11:20 UTC  DONE  all conditions hold
```
