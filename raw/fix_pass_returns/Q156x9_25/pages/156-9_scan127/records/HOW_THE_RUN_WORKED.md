# How the run worked: Q156x9_25_156-9_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_25_156-9_127

Page: cote 156-9, scan 127. Written by tools/done.py from out/progress.log, 2026-12-03 14:47:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 15 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:25:00 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-03 14:26:11 UTC  CROP  P02 P02_c01.jpg scan_box=1116,170,1432,322 size=700x337
2026-12-03 14:26:11 UTC  CROP  P03 P03_c01.jpg scan_box=257,293,536,436 size=700x359
2026-12-03 14:26:11 UTC  CROP  P04 P04_c01.jpg scan_box=1112,315,1392,418 size=700x258
2026-12-03 14:26:12 UTC  CROP  P05 P05_c01.jpg scan_box=1391,300,1501,399 size=700x630
2026-12-03 14:26:12 UTC  CROP  P06 P06_c01.jpg scan_box=254,428,650,556 size=700x226
2026-12-03 14:26:12 UTC  CROP  P07 P07_c01.jpg scan_box=1176,607,1300,698 size=700x514
2026-12-03 14:26:12 UTC  CROP  P08 P08_c01.jpg scan_box=1476,710,1634,811 size=700x447
2026-12-03 14:26:12 UTC  CROP  P09 P09_c01.jpg scan_box=246,920,328,980 size=700x512
2026-12-03 14:26:12 UTC  CROP  P10 P10_c01.jpg scan_box=1176,815,1477,932 size=700x272
2026-12-03 14:26:12 UTC  CROP  P11 P11_c01.jpg scan_box=1003,1066,1076,1111 size=700x432
2026-12-03 14:26:13 UTC  CROP  P12 P12_c01.jpg scan_box=550,1181,1046,1255 size=700x104
2026-12-03 14:26:13 UTC  CROP  P13 P13_c01.jpg scan_box=982,1443,1204,1574 size=700x413
2026-12-03 14:26:13 UTC  CROP  P14 P14_c01.jpg scan_box=261,1868,539,1943 size=700x189
2026-12-03 14:26:13 UTC  CROP  P16 P16_c01.jpg scan_box=832,1889,1228,2036 size=700x260
2026-12-03 14:26:13 UTC  CROP  P17 P17_c01.jpg scan_box=260,2089,358,2152 size=700x450
2026-12-03 14:26:13 UTC  CROP  P18 P18_c01.jpg scan_box=1130,2005,1242,2076 size=700x444
2026-12-03 14:26:14 UTC  CROP  P19 P19_c01.jpg scan_box=477,2138,634,2202 size=700x285
2026-12-03 14:26:14 UTC  CROP  P20 P20_c01.jpg scan_box=847,2100,1169,2220 size=700x261
2026-12-03 14:27:31 UTC  CROP  P07 P07_c02.jpg scan_box=1363,486,1616,615 size=700x357 on=G02
2026-12-03 14:27:58 UTC  READINGS  places=19 letters=29 seen_sha256=26646bdbe426c0a3e725aa9fbf95503ac06dcaa1d6b1d180696216daf2e0ab60
2026-12-03 14:29:56 UTC  APPLY  places=19 changed=16 page_sha256=81f8207954c792300490a14c5cd2ca41bc3b37212bbfec149680a80573e0c23e answers_sha256=8196bd8958855bcb2e75d6b34fe373c8a88f2a0728f0f7289939a5e94cbd71c8 unknown_commands=0
2026-12-03 14:29:56 UTC  DONE  all conditions hold
2026-12-03 14:47:38 UTC  APPLY  places=19 changed=16 page_sha256=04e44d2757cb6b417b250d8d6cce31284e383b0a3d848b3a509cb0f6627b0db6 answers_sha256=61138343316b531ff55f2af5d2a97f2c7aa96c32ade52eb40a9e7c6c22c9c841 unknown_commands=0
2026-12-03 14:47:38 UTC  DONE  all conditions hold
```
