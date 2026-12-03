# How the run worked: Q64_14_64_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_14_64_017

Page: cote 64, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:17 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=27
2026-12-03 15:13:01 UTC  CROP  P02 P02_c01.jpg scan_box=1179,115,1535,180 size=700x128
2026-12-03 15:13:01 UTC  CROP  P03 P03_c01.jpg scan_box=1158,200,1249,246 size=700x354
2026-12-03 15:13:02 UTC  CROP  P04 P04_c01.jpg scan_box=561,248,1074,353 size=700x143
2026-12-03 15:13:02 UTC  CROP  P05 P05_c01.jpg scan_box=260,378,394,451 size=700x381
2026-12-03 15:13:02 UTC  CROP  P06 P06_c01.jpg scan_box=889,394,1114,491 size=700x302
2026-12-03 15:13:03 UTC  CROP  P07 P07_c01.jpg scan_box=1124,496,1264,563 size=700x335
2026-12-03 15:13:03 UTC  CROP  P09 P09_c01.jpg scan_box=1301,565,1648,632 size=700x135
2026-12-03 15:13:03 UTC  CROP  P11 P11_c01.jpg scan_box=823,839,937,919 size=700x491
2026-12-03 15:13:04 UTC  CROP  P14 P14_c01.jpg scan_box=494,1032,822,1120 size=700x188
2026-12-03 15:13:04 UTC  CROP  P15 P15_c01.jpg scan_box=259,1043,356,1136 size=700x671
2026-12-03 15:13:04 UTC  CROP  P16 P16_c01.jpg scan_box=1372,962,1657,1076 size=700x280
2026-12-03 15:13:05 UTC  CROP  P17 P17_c01.jpg scan_box=409,1121,603,1217 size=700x346
2026-12-03 15:13:05 UTC  CROP  P18 P18_c01.jpg scan_box=941,1252,1234,1384 size=700x315
2026-12-03 15:13:05 UTC  CROP  P18 P18_c02.jpg scan_box=572,1200,893,1338 size=700x301
2026-12-03 15:13:05 UTC  CROP  P25 P25_c01.jpg scan_box=1059,2025,1178,2095 size=700x412
2026-12-03 15:13:06 UTC  CROP  P27 P27_c01.jpg scan_box=239,2231,482,2323 size=700x265
2026-12-03 15:13:06 UTC  CROP  P28 P28_c01.jpg scan_box=26,1439,232,1657 size=661x700
2026-12-03 15:14:54 UTC  CROP  P06 P06_c02.jpg scan_box=645,434,941,489 size=700x130
2026-12-03 15:14:54 UTC  CROP  P18 P18_c03.jpg scan_box=1185,1163,1485,1251 size=700x205
2026-12-03 15:14:54 UTC  CROP  P28 P28_c02.jpg scan_box=378,816,621,1096 size=608x700 on=page.jpg
2026-12-03 15:16:01 UTC  READINGS  places=21 letters=42 seen_sha256=7b6c0bce552c1c9cc3bb5d3d46da16b8d00424e8aa391f286b527dc4fe381239
2026-12-03 15:17:46 UTC  CROP  P20 P20_c01.jpg scan_box=243,1931,459,2004 size=700x237
2026-12-03 15:17:47 UTC  CROP  P22 P22_c01.jpg scan_box=1383,1863,1573,1937 size=700x273
2026-12-03 15:17:47 UTC  CROP  X01 X01_c01.jpg scan_box=1501,63,1592,130 size=700x515 on=G01
2026-12-03 15:17:47 UTC  CROP  P12 P12_c01.jpg scan_box=259,948,385,1039 size=700x506
2026-12-03 15:17:47 UTC  CROP  P11 P11_c02.jpg scan_box=1233,820,1477,905 size=700x244
2026-12-03 15:19:53 UTC  CROP  P13 P13_c01.jpg scan_box=242,1047,497,1137 size=700x247
2026-12-03 15:24:28 UTC  APPLY  places=21 changed=10 page_sha256=3c7f20035eb6e9e0a78a6b4d9dd311aa158e9a102046d15cd858cc84ff667cd5 answers_sha256=f097e50bbaef81cde6d4d3c90261094384112eb4658f5a9633fb981c57bf8136 unknown_commands=1
2026-12-03 15:24:29 UTC  DONE  all conditions hold
2026-12-03 15:25:10 UTC  DONE  all conditions hold
```
