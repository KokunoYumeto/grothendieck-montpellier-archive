# How the run worked: Q123_03_123_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_03_123_031

Page: cote 123, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:01 UTC  PLACES  places=18 pictures=2 his=7 placed_by_map=16
2026-12-03 15:37:59 UTC  CROP  P01 P01_c01.jpg scan_box=535,336,756,426 size=700x285
2026-12-03 15:38:00 UTC  CROP  P01 P01_c02.jpg scan_box=557,490,762,655 size=700x563
2026-12-03 15:38:00 UTC  CROP  P02 P02_c01.jpg scan_box=781,687,963,752 size=700x250 on=G02
2026-12-03 15:38:00 UTC  CROP  P03 P03_c01.jpg scan_box=1078,687,1195,746 size=700x353 on=G02
2026-12-03 15:38:00 UTC  CROP  P04 P04_c01.jpg scan_box=1185,742,1357,819 size=700x313
2026-12-03 15:38:01 UTC  CROP  P07 P07_c01.jpg scan_box=844,804,1001,879 size=700x334
2026-12-03 15:38:01 UTC  CROP  P08 P08_c01.jpg scan_box=1075,792,1304,865 size=700x223
2026-12-03 15:38:01 UTC  CROP  P09 P09_c01.jpg scan_box=1548,765,1755,847 size=700x277
2026-12-03 15:38:02 UTC  CROP  P11 P11_c01.jpg scan_box=390,898,621,978 size=700x242
2026-12-03 15:38:02 UTC  CROP  P12 P12_c01.jpg scan_box=1051,845,1447,996 size=700x267
2026-12-03 15:38:02 UTC  CROP  P12 P12_c02.jpg scan_box=1430,836,1757,986 size=700x321
2026-12-03 15:38:02 UTC  CROP  P13 P13_c01.jpg scan_box=780,1111,984,1220 size=700x374
2026-12-03 15:38:03 UTC  CROP  P14 P14_c01.jpg scan_box=1377,1097,1599,1186 size=700x281
2026-12-03 15:38:03 UTC  CROP  P15 P15_c01.jpg scan_box=1592,1083,1802,1179 size=700x320
2026-12-03 15:38:03 UTC  CROP  P16 P16_c01.jpg scan_box=1321,1167,1760,1266 size=700x158
2026-12-03 15:38:03 UTC  CROP  P16 P16_c02.jpg scan_box=1790,1137,2117,1281 size=700x308
2026-12-03 15:38:04 UTC  CROP  P17 P17_c01.jpg scan_box=612,16,1224,88 size=700x82 on=G01
2026-12-03 15:38:04 UTC  CROP  P17 P17_c02.jpg scan_box=1402,16,2080,84 size=700x70 on=G01
2026-12-03 15:38:04 UTC  CROP  P18 P18_c01.jpg scan_box=859,626,1518,702 size=700x81 on=G02
2026-12-03 15:38:04 UTC  CROP  P19 P19_c01.jpg scan_box=105,768,329,863 size=700x297 on=G02
2026-12-03 15:40:25 UTC  CROP  P17 P17_c03.jpg scan_box=1176,16,1459,87 size=700x176 on=G01
2026-12-03 15:40:26 UTC  CROP  P05 P05_c01.jpg scan_box=579,820,829,893 size=700x204
2026-12-03 15:41:38 UTC  READINGS  places=18 letters=35 seen_sha256=a097034cbff376c7a5c2f9eddbabc67d1ddfdfdcb2c8cacd55f5f4c229a18857
2026-12-03 15:43:10 UTC  CROP  P12 P12_c03.jpg scan_box=1083,888,1189,934 size=700x304
2026-12-03 15:45:25 UTC  APPLY  places=18 changed=8 page_sha256=87df1a5b19a6be64b04f0d831add4eb0fbf3a5486f16af8fd60270d48b2ba761 answers_sha256=771341f40f8919044b7f32401b94cc45272e1de4785d0dd40715833f4e814498 unknown_commands=0
2026-12-03 15:45:25 UTC  DONE  all conditions hold
2026-12-03 16:02:12 UTC  DONE  all conditions hold
```
