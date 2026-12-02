# How the run worked: Q130_05_130_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_05_130_039

Page: cote 130, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:06 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=25
2026-12-02 12:51:03 UTC  CROP  P02 P02_c01.jpg scan_box=1176,13,1658,134 size=700x176
2026-12-02 12:51:03 UTC  CROP  P08 P08_c01.jpg scan_box=1313,391,1620,496 size=700x239
2026-12-02 12:51:04 UTC  CROP  P09 P09_c01.jpg scan_box=453,562,580,633 size=700x391
2026-12-02 12:51:04 UTC  CROP  P11 P11_c01.jpg scan_box=956,697,1122,780 size=700x350
2026-12-02 12:51:05 UTC  CROP  P12 P12_c01.jpg scan_box=711,1147,863,1211 size=700x295
2026-12-02 12:51:05 UTC  CROP  P13 P13_c01.jpg scan_box=569,1268,666,1362 size=700x678
2026-12-02 12:51:06 UTC  CROP  P14 P14_c01.jpg scan_box=1477,1241,1678,1330 size=700x310
2026-12-02 12:51:06 UTC  CROP  P15 P15_c01.jpg scan_box=486,1401,557,1496 size=523x700
2026-12-02 12:51:07 UTC  CROP  P16 P16_c01.jpg scan_box=1427,1355,1679,1447 size=700x256
2026-12-02 12:51:07 UTC  CROP  P17 P17_c01.jpg scan_box=504,1498,588,1594 size=612x700
2026-12-02 12:51:08 UTC  CROP  P23 P23_c01.jpg scan_box=1358,1926,1665,2006 size=700x182
2026-12-02 12:51:09 UTC  CROP  P26 P26_c01.jpg scan_box=18,15,340,185 size=700x370 on=G01
2026-12-02 12:52:14 UTC  CROP  P02 P02_c02.jpg scan_box=1431,18,1661,97 size=700x240
2026-12-02 12:52:15 UTC  CROP  P11 P11_c02.jpg scan_box=289,673,609,834 size=700x352 on=page.jpg
2026-12-02 12:52:15 UTC  CROP  P11 P11_c03.jpg scan_box=879,841,1257,979 size=700x256
2026-12-02 12:52:16 UTC  CROP  P23 P23_c02.jpg scan_box=384,2049,675,2111 size=700x149
2026-12-02 12:53:05 UTC  READINGS  places=12 letters=24 seen_sha256=0b1b4cef925320e7ec216569461f647937b0c37648f0b0ab51851643be43b69e
2026-12-02 12:56:04 UTC  APPLY  places=12 changed=5 page_sha256=6be805aaa4749f3e63543dfd64d2c0a17371d4691b70ed8c389569cec8b5fde8 answers_sha256=0e9fe0fd58b850101064d02b4fe2c90f67acea713394f919ea33886bbc8fa093 unknown_commands=0
2026-12-02 12:56:04 UTC  DONE  all conditions hold
2026-12-02 13:07:15 UTC  DONE  all conditions hold
```
