# How the run worked: Q161x5_02_161-5_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_02_161-5_025

Page: cote 161-5, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 08:36:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:28:44 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=25
2026-12-03 08:29:45 UTC  CROP  P02 P02_c01.jpg scan_box=770,164,1158,257 size=700x168
2026-12-03 08:29:45 UTC  CROP  P03 P03_c01.jpg scan_box=548,244,839,348 size=700x250
2026-12-03 08:29:45 UTC  CROP  P05 P05_c01.jpg scan_box=469,346,883,488 size=700x240
2026-12-03 08:29:45 UTC  CROP  P06 P06_c01.jpg scan_box=1107,347,1545,472 size=700x200
2026-12-03 08:29:46 UTC  CROP  P06 P06_c02.jpg scan_box=926,458,1383,627 size=700x259
2026-12-03 08:29:46 UTC  CROP  P07 P07_c01.jpg scan_box=886,596,1327,703 size=700x170
2026-12-03 08:29:46 UTC  CROP  P08 P08_c01.jpg scan_box=203,488,275,554 size=700x642
2026-12-03 08:29:46 UTC  CROP  P09 P09_c01.jpg scan_box=457,641,812,781 size=700x276
2026-12-03 08:29:46 UTC  CROP  P11 P11_c01.jpg scan_box=1184,689,1311,757 size=700x375
2026-12-03 08:29:46 UTC  CROP  P13 P13_c01.jpg scan_box=782,767,1345,887 size=700x149
2026-12-03 08:29:46 UTC  CROP  P14 P14_c01.jpg scan_box=1384,766,1697,878 size=700x250
2026-12-03 08:29:47 UTC  CROP  P15 P15_c01.jpg scan_box=600,1080,1249,1285 size=700x221
2026-12-03 08:29:47 UTC  CROP  P16 P16_c01.jpg scan_box=838,1330,1172,1431 size=700x212
2026-12-03 08:29:47 UTC  CROP  P17 P17_c01.jpg scan_box=1132,1326,1377,1401 size=700x214
2026-12-03 08:29:47 UTC  CROP  P18 P18_c01.jpg scan_box=1169,1352,1344,1431 size=700x316
2026-12-03 08:29:47 UTC  CROP  P22 P22_c01.jpg scan_box=713,1468,1013,1574 size=700x247
2026-12-03 08:29:47 UTC  CROP  P22 P22_c02.jpg scan_box=1058,1543,1681,1750 size=700x233
2026-12-03 08:29:47 UTC  CROP  P24 P24_c01.jpg scan_box=1041,1743,1255,1835 size=700x301
2026-12-03 08:29:48 UTC  CROP  P25 P25_c01.jpg scan_box=655,1810,1053,1874 size=700x113
2026-12-03 08:31:03 UTC  CROP  P03 P03_c02.jpg scan_box=631,242,734,348 size=680x700
2026-12-03 08:31:03 UTC  CROP  P06 P06_c03.jpg scan_box=1040,467,1187,568 size=700x481
2026-12-03 08:31:03 UTC  CROP  P25 P25_c02.jpg scan_box=940,1809,1051,1870 size=700x385
2026-12-03 08:31:04 UTC  CROP  P27 P27_c01.jpg scan_box=102,915,420,988 size=700x161 on=G03
2026-12-03 08:31:04 UTC  CROP  P28 P28_c01.jpg scan_box=113,470,243,721 size=363x700 on=page.jpg
2026-12-03 08:31:04 UTC  CROP  P29 P29_c01.jpg scan_box=286,1246,761,1431 size=700x273 on=page.jpg
2026-12-03 08:32:07 UTC  READINGS  places=20 letters=37 seen_sha256=b52041ae978aa47a22ada4187a7d508467f0239038e45ca016dab0d081603336
2026-12-03 08:33:06 UTC  CROP  P28 P28_c02.jpg scan_box=100,917,420,990 size=700x160 on=G03
2026-12-03 08:33:06 UTC  CROP  P29 P29_c02.jpg scan_box=282,1379,411,1443 size=700x347 on=G03
2026-12-03 08:36:00 UTC  APPLY-STOPPED  rows P15 and P28 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:36:38 UTC  APPLY  places=20 changed=11 page_sha256=3531b60e0438f1ccf722d62025caa9de706381f4024979f3d58374d91d39472a answers_sha256=08fcb0713af9e5f5e78cbe2592250f7a78fe174fbb26f0d6c5d8fac2f54d34d2 unknown_commands=1
2026-12-03 08:36:38 UTC  DONE  all conditions hold
2026-12-03 08:36:56 UTC  APPLY  places=20 changed=11 page_sha256=0057e1d3bf0490ce31398bf337abbbdfe2aca47694e50428fedbf610f8ad1153 answers_sha256=84092c912d32c796c7f7054161cdaa5864b027c2292c96058af162b4c7ad290a unknown_commands=0
2026-12-03 08:36:56 UTC  DONE  all conditions hold
```
