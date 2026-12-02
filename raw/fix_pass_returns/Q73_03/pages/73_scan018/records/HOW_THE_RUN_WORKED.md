# How the run worked: Q73_03_73_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_03_73_018

Page: cote 73, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: X01 (none).

## The log

```
2026-12-02 12:29:45 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=8
2026-12-02 12:31:05 UTC  CROP  P01 P01_c01.jpg scan_box=784,17,1088,118 size=700x233
2026-12-02 12:31:05 UTC  CROP  P02 P02_c01.jpg scan_box=155,207,239,295 size=668x700 on=page.jpg
2026-12-02 12:31:05 UTC  CROP  P03 P03_c01.jpg scan_box=391,203,459,291 size=541x700 on=page.jpg
2026-12-02 12:31:05 UTC  CROP  P04 P04_c01.jpg scan_box=247,279,319,363 size=600x700 on=page.jpg
2026-12-02 12:31:06 UTC  CROP  P05 P05_c01.jpg scan_box=307,87,395,179 size=670x700 on=page.jpg
2026-12-02 12:31:06 UTC  CROP  P06 P06_c01.jpg scan_box=550,314,723,389 size=700x303
2026-12-02 12:31:06 UTC  CROP  P07 P07_c01.jpg scan_box=628,1074,711,1176 size=570x700
2026-12-02 12:31:06 UTC  CROP  P07 P07_c02.jpg scan_box=1190,745,1291,849 size=680x700
2026-12-02 12:31:06 UTC  CROP  P08 P08_c01.jpg scan_box=952,1329,1117,1441 size=700x475
2026-12-02 12:31:06 UTC  CROP  P09 P09_c01.jpg scan_box=212,1522,286,1578 size=700x530 on=G05
2026-12-02 12:31:07 UTC  CROP  P10 P10_c01.jpg scan_box=343,1532,400,1583 size=700x626 on=G05
2026-12-02 12:31:07 UTC  CROP  P11 P11_c01.jpg scan_box=341,1658,414,1701 size=700x412 on=G05
2026-12-02 12:31:07 UTC  CROP  P12 P12_c01.jpg scan_box=167,1645,236,1705 size=700x609 on=G05
2026-12-02 12:31:07 UTC  CROP  P13 P13_c01.jpg scan_box=1198,1525,1325,1623 size=700x540
2026-12-02 12:31:07 UTC  CROP  P14 P14_c01.jpg scan_box=612,1809,705,1894 size=700x640
2026-12-02 12:31:08 UTC  CROP  P15 P15_c01.jpg scan_box=900,2001,1045,2121 size=700x579
2026-12-02 12:31:08 UTC  CROP  P16 P16_c01.jpg scan_box=316,2211,713,2283 size=700x127
2026-12-02 12:31:59 UTC  CROP  P06 P06_c02.jpg scan_box=1247,520,1344,601 size=700x585
2026-12-02 12:31:59 UTC  CROP  P08 P08_c02.jpg scan_box=1322,1227,1515,1525 size=453x700
2026-12-02 12:31:59 UTC  CROP  P13 P13_c02.jpg scan_box=1260,1548,1589,1760 size=700x451
2026-12-02 12:32:33 UTC  READINGS  places=16 letters=32 seen_sha256=6c1c69e70e4b6f3d60c8b80626727916f90339c3dcc7b3069d89f435e7d956ab
2026-12-02 12:36:38 UTC  APPLY  places=16 changed=8 page_sha256=c2ead52ee604f29f2bbbbcbfae9b844276c3251bee7996d03e92c2e7cb042e4f answers_sha256=452b027e7b5454b0657d3aad5b09478d0b41b1ba05b0ba22bdfc34458ade011c unknown_commands=0
2026-12-02 12:36:38 UTC  DONE  all conditions hold
2026-12-02 12:51:29 UTC  DONE  all conditions hold
```
