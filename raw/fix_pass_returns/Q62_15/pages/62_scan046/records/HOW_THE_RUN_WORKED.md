# How the run worked: Q62_15_62_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_15_62_046

Page: cote 62, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:46 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=17
2026-12-02 12:35:53 UTC  CROP  P01 P01_c01.jpg scan_box=231,170,539,260 size=700x205
2026-12-02 12:35:54 UTC  CROP  P02 P02_c01.jpg scan_box=565,266,698,347 size=700x426
2026-12-02 12:35:55 UTC  CROP  P03 P03_c01.jpg scan_box=781,264,1014,350 size=700x258
2026-12-02 12:35:55 UTC  CROP  P05 P05_c01.jpg scan_box=243,488,328,564 size=700x626
2026-12-02 12:35:56 UTC  CROP  P06 P06_c01.jpg scan_box=275,618,944,714 size=700x100
2026-12-02 12:35:57 UTC  CROP  P07 P07_c01.jpg scan_box=1116,603,1352,707 size=700x308
2026-12-02 12:35:58 UTC  CROP  P08 P08_c01.jpg scan_box=267,818,318,885 size=533x700
2026-12-02 12:35:58 UTC  CROP  P09 P09_c01.jpg scan_box=413,815,494,884 size=700x596
2026-12-02 12:35:59 UTC  CROP  P10 P10_c01.jpg scan_box=911,805,1211,915 size=700x257
2026-12-02 12:35:59 UTC  CROP  P11 P11_c01.jpg scan_box=271,920,594,1002 size=700x178
2026-12-02 12:36:00 UTC  CROP  P13 P13_c01.jpg scan_box=658,1257,856,1337 size=700x283
2026-12-02 12:36:01 UTC  CROP  P14 P14_c01.jpg scan_box=936,1247,1017,1346 size=573x700
2026-12-02 12:36:01 UTC  CROP  P14 P14_c02.jpg scan_box=1386,1236,1523,1349 size=700x577
2026-12-02 12:36:02 UTC  CROP  P15 P15_c01.jpg scan_box=1239,1368,1593,1474 size=700x210
2026-12-02 12:36:03 UTC  CROP  P16 P16_c01.jpg scan_box=860,1480,938,1554 size=700x664
2026-12-02 12:36:03 UTC  CROP  P17 P17_c01.jpg scan_box=305,1917,545,2005 size=700x257
2026-12-02 12:37:17 UTC  READINGS  places=15 letters=30 seen_sha256=48d32190295d4df8cb2f417bb65da4f6ca9a0df84a15e11bbcff79f239e24dc3
2026-12-02 12:39:38 UTC  CROP  P14 P14_c03.jpg scan_box=283,1364,440,1463 size=700x441
2026-12-02 12:39:39 UTC  CROP  X01 X01_c01.jpg scan_box=246,489,626,594 size=700x193 on=G01
2026-12-02 12:39:40 UTC  CROP  X02 X02_c01.jpg scan_box=1085,481,1577,599 size=700x168 on=G01
2026-12-02 12:41:35 UTC  APPLY  places=15 changed=7 page_sha256=309f286deeca0aa0370ef9bab99266a3dd556b126e0e1caac739c50c72c2d304 answers_sha256=0ee0fb8031dc7c10ac8e7542c5a7561686afab121466ded40564d46fbb9cb0d3 unknown_commands=0
2026-12-02 12:41:35 UTC  DONE  all conditions hold
2026-12-02 13:03:39 UTC  DONE  all conditions hold
```
