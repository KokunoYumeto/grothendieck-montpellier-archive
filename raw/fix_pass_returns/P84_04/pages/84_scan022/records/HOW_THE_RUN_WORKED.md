# How the run worked: P84_04_84_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_04_84_022

Page: cote 84, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 08:20:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 07:59:27 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=23
2026-12-02 08:00:36 UTC  CROP  P01 P01_c01.jpg scan_box=363,56,430,134 size=601x700
2026-12-02 08:00:36 UTC  CROP  P02 P02_c01.jpg scan_box=1128,25,1604,138 size=700x166
2026-12-02 08:00:36 UTC  CROP  P04 P04_c01.jpg scan_box=1219,152,1554,243 size=700x190
2026-12-02 08:00:36 UTC  CROP  P06 P06_c01.jpg scan_box=238,383,353,463 size=700x487
2026-12-02 08:00:36 UTC  CROP  P07 P07_c01.jpg scan_box=229,481,643,575 size=700x159
2026-12-02 08:00:36 UTC  CROP  P08 P08_c01.jpg scan_box=309,588,401,657 size=700x525
2026-12-02 08:00:37 UTC  CROP  P09 P09_c01.jpg scan_box=512,608,746,697 size=700x266
2026-12-02 08:00:37 UTC  CROP  P09 P09_c02.jpg scan_box=782,591,1250,679 size=700x132
2026-12-02 08:00:37 UTC  CROP  P10 P10_c01.jpg scan_box=319,672,453,766 size=700x491
2026-12-02 08:00:37 UTC  CROP  P12 P12_c01.jpg scan_box=208,1032,335,1120 size=700x485
2026-12-02 08:00:37 UTC  CROP  P13 P13_c01.jpg scan_box=1058,1050,1143,1138 size=676x700
2026-12-02 08:00:37 UTC  CROP  P14 P14_c01.jpg scan_box=318,1247,433,1334 size=700x530
2026-12-02 08:00:37 UTC  CROP  P15 P15_c01.jpg scan_box=507,1302,863,1408 size=700x208
2026-12-02 08:00:37 UTC  CROP  P16 P16_c01.jpg scan_box=632,1371,782,1470 size=700x462
2026-12-02 08:00:38 UTC  CROP  P17 P17_c01.jpg scan_box=1330,1311,1667,1424 size=700x235
2026-12-02 08:00:38 UTC  CROP  P18 P18_c01.jpg scan_box=525,1457,916,1552 size=700x170
2026-12-02 08:00:38 UTC  CROP  P19 P19_c01.jpg scan_box=552,1567,688,1657 size=700x463
2026-12-02 08:00:38 UTC  CROP  P20 P20_c01.jpg scan_box=794,1518,1053,1631 size=700x305
2026-12-02 08:00:38 UTC  CROP  P22 P22_c01.jpg scan_box=690,2073,955,2157 size=700x222
2026-12-02 08:02:09 UTC  READINGS  places=18 letters=36 seen_sha256=a40ce00aeff08b4f80f3302db6c316a7e5934e7541860b9a71f25d556a48d560
2026-12-02 08:03:15 UTC  CROP  P09 P09_c03.jpg scan_box=815,614,1011,679 size=700x232
2026-12-02 08:03:15 UTC  CROP  P03 P03_c01.jpg scan_box=396,169,705,264 size=700x215
2026-12-02 08:04:34 UTC  APPLY  places=18 changed=7 page_sha256=55df04dcd2145b38468b22d691025adb2ad5fdea6fc9c82fa868b8621dd0cab9 answers_sha256=d8aded1e9c821dc9258d281e9615abc3111cd6b59d7399beea90231c9be30de0 unknown_commands=0
2026-12-02 08:04:34 UTC  DONE  all conditions hold
2026-12-02 08:20:07 UTC  DONE  all conditions hold
```
