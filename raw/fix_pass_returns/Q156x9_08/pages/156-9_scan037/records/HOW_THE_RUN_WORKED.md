# How the run worked: Q156x9_08_156-9_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_08_156-9_037

Page: cote 156-9, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:36 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-03 15:17:42 UTC  CROP  P01 P01_c01.jpg scan_box=1084,112,1522,202 size=700x144
2026-12-03 15:17:42 UTC  CROP  P02 P02_c01.jpg scan_box=1503,356,1642,425 size=700x347
2026-12-03 15:17:42 UTC  CROP  P08 P08_c01.jpg scan_box=478,1210,738,1308 size=700x264
2026-12-03 15:17:42 UTC  CROP  P09 P09_c01.jpg scan_box=619,1299,847,1397 size=700x301
2026-12-03 15:17:43 UTC  CROP  P10 P10_c01.jpg scan_box=1358,1360,1662,1514 size=700x355
2026-12-03 15:17:43 UTC  CROP  P12 P12_c01.jpg scan_box=1257,1619,1584,1688 size=700x148
2026-12-03 15:17:43 UTC  CROP  P14 P14_c01.jpg scan_box=596,1844,679,1925 size=700x683
2026-12-03 15:17:43 UTC  CROP  P14 P14_c02.jpg scan_box=715,1826,803,1914 size=700x700
2026-12-03 15:17:44 UTC  CROP  P14 P14_c03.jpg scan_box=855,1827,936,1929 size=556x700
2026-12-03 15:17:44 UTC  CROP  P14 P14_c04.jpg scan_box=969,1834,1086,1924 size=700x538
2026-12-03 15:17:44 UTC  CROP  P15 P15_c01.jpg scan_box=1346,2007,1449,2073 size=700x449
2026-12-03 15:17:44 UTC  CROP  P16 P16_c01.jpg scan_box=542,2099,677,2174 size=700x389
2026-12-03 15:17:44 UTC  CROP  P16 P16_c02.jpg scan_box=676,2095,907,2177 size=700x248
2026-12-03 15:17:45 UTC  CROP  P17 P17_c01.jpg scan_box=1080,2057,1156,2161 size=512x700
2026-12-03 15:19:19 UTC  READINGS  places=11 letters=18 seen_sha256=694fa68a6f7d6f6aad6c8440018c8184768a32c4d9a7e1f7076016bfad4ac3cc
2026-12-03 15:21:33 UTC  CROP  P11 P11_c01.jpg scan_box=1540,1534,1672,1612 size=700x414
2026-12-03 15:24:06 UTC  APPLY  places=11 changed=8 page_sha256=c0bcd8b318ae280443a47cce239715ca0397297fd8b41e95f92ed98ed09cde8e answers_sha256=d1a5646628fd8395f1462c4956c1069d23e06343da1a5c7bb52f32d9d66407cb unknown_commands=0
2026-12-03 15:24:06 UTC  DONE-NOT-YET  2 missing
2026-12-03 15:24:26 UTC  CROP  X01 X01_c01.jpg scan_box=745,367,1077,450 size=700x175 on=G02
2026-12-03 15:24:26 UTC  CROP  X02 X02_c01.jpg scan_box=1440,688,1656,799 size=700x360 on=G03
2026-12-03 15:24:44 UTC  APPLY  places=11 changed=8 page_sha256=c0bcd8b318ae280443a47cce239715ca0397297fd8b41e95f92ed98ed09cde8e answers_sha256=d1a5646628fd8395f1462c4956c1069d23e06343da1a5c7bb52f32d9d66407cb unknown_commands=0
2026-12-03 15:24:44 UTC  DONE  all conditions hold
```
