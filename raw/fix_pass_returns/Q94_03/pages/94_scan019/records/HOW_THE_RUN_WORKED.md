# How the run worked: Q94_03_94_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_03_94_019

Page: cote 94, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P05 (none (G02 x0.91)).

## The log

```
2026-12-02 12:24:35 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-02 12:26:03 UTC  CROP  P02 P02_c01.jpg scan_box=648,249,884,332 size=700x246
2026-12-02 12:26:03 UTC  CROP  P02 P02_c02.jpg scan_box=1082,249,1228,334 size=700x408
2026-12-02 12:26:03 UTC  CROP  P03 P03_c01.jpg scan_box=708,332,1031,419 size=700x189
2026-12-02 12:26:03 UTC  CROP  P04 P04_c01.jpg scan_box=632,515,932,590 size=700x175
2026-12-02 12:26:04 UTC  CROP  P04 P04_c02.jpg scan_box=698,593,919,664 size=700x225
2026-12-02 12:26:04 UTC  CROP  P06 P06_c01.jpg scan_box=426,787,506,853 size=700x578
2026-12-02 12:26:04 UTC  CROP  P07 P07_c01.jpg scan_box=497,881,782,957 size=700x187
2026-12-02 12:26:04 UTC  CROP  P08 P08_c01.jpg scan_box=673,1020,878,1112 size=700x314
2026-12-02 12:26:05 UTC  CROP  P09 P09_c01.jpg scan_box=914,1013,1123,1100 size=700x291
2026-12-02 12:26:05 UTC  CROP  P10 P10_c01.jpg scan_box=1155,1004,1280,1109 size=700x588
2026-12-02 12:26:06 UTC  CROP  P11 P11_c01.jpg scan_box=511,1150,815,1257 size=700x246
2026-12-02 12:26:06 UTC  CROP  P11 P11_c02.jpg scan_box=1474,1129,1679,1251 size=700x417
2026-12-02 12:26:07 UTC  CROP  P12 P12_c01.jpg scan_box=769,1438,886,1527 size=700x532
2026-12-02 12:26:07 UTC  CROP  P13 P13_c01.jpg scan_box=576,1519,970,1693 size=700x309
2026-12-02 12:26:07 UTC  CROP  P13 P13_c02.jpg scan_box=1038,1503,1332,1614 size=700x264
2026-12-02 12:26:08 UTC  CROP  P13 P13_c03.jpg scan_box=1169,1590,1479,1787 size=700x445
2026-12-02 12:26:08 UTC  CROP  P14 P14_c01.jpg scan_box=810,1773,1169,1882 size=700x213
2026-12-02 12:26:09 UTC  CROP  P14 P14_c02.jpg scan_box=1276,1772,1379,1856 size=700x571
2026-12-02 12:26:09 UTC  CROP  P15 P15_c01.jpg scan_box=592,1962,987,2102 size=700x248
2026-12-02 12:26:09 UTC  CROP  P15 P15_c02.jpg scan_box=1049,1956,1456,2083 size=700x218
2026-12-02 12:26:09 UTC  CROP  P17 P17_c01.jpg scan_box=54,1358,413,1531 size=700x337 on=G04
2026-12-02 12:29:58 UTC  READINGS  places=15 letters=29 seen_sha256=cd49afcdcda747bd9dc6c1ec9d4c291e7c16d79d19814940303b8db4d812120c
2026-12-02 12:32:07 UTC  CROP  X01 X01_c01.jpg scan_box=483,403,690,500 size=700x328 on=G02
2026-12-02 12:35:48 UTC  APPLY  places=15 changed=12 page_sha256=2f9572b33d7e5160c1effc3838a410c1cd2774aa589be304f3a14d4de67f74ee answers_sha256=4fbd96dccc62f542807abe30459e1f36fc35a419f78f2cdba0a9f96e7df85842 unknown_commands=0
2026-12-02 12:35:48 UTC  DONE  all conditions hold
2026-12-02 12:40:33 UTC  APPLY  places=15 changed=12 page_sha256=2f9572b33d7e5160c1effc3838a410c1cd2774aa589be304f3a14d4de67f74ee answers_sha256=4fbd96dccc62f542807abe30459e1f36fc35a419f78f2cdba0a9f96e7df85842 unknown_commands=0
2026-12-02 12:40:33 UTC  DONE  all conditions hold
2026-12-02 12:45:59 UTC  DONE  all conditions hold
```
