# How the run worked: Q86_03_86_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_03_86_019

Page: cote 86, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:06 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=26
2026-12-02 12:06:43 UTC  CROP  P01 P01_c01.jpg scan_box=565,83,815,198 size=700x322
2026-12-02 12:06:43 UTC  CROP  P01 P01_c02.jpg scan_box=799,201,1284,286 size=700x123
2026-12-02 12:06:43 UTC  CROP  P02 P02_c01.jpg scan_box=258,273,533,388 size=700x293
2026-12-02 12:06:43 UTC  CROP  P02 P02_c02.jpg scan_box=244,403,444,479 size=700x266
2026-12-02 12:06:43 UTC  CROP  P04 P04_c01.jpg scan_box=537,658,699,729 size=700x307
2026-12-02 12:06:43 UTC  CROP  P06 P06_c01.jpg scan_box=775,696,1012,806 size=700x325
2026-12-02 12:06:44 UTC  CROP  P07 P07_c01.jpg scan_box=1009,704,1177,797 size=700x388
2026-12-02 12:06:44 UTC  CROP  P08 P08_c01.jpg scan_box=1018,780,1150,851 size=700x377
2026-12-02 12:06:44 UTC  CROP  P09 P09_c01.jpg scan_box=1131,765,1403,862 size=700x250
2026-12-02 12:06:44 UTC  CROP  P10 P10_c01.jpg scan_box=1001,843,1126,927 size=700x470
2026-12-02 12:06:44 UTC  CROP  P11 P11_c01.jpg scan_box=1155,842,1283,919 size=700x421
2026-12-02 12:06:44 UTC  CROP  P12 P12_c01.jpg scan_box=1306,840,1511,933 size=700x318
2026-12-02 12:06:44 UTC  CROP  P13 P13_c01.jpg scan_box=501,1263,663,1334 size=700x307
2026-12-02 12:06:45 UTC  CROP  P15 P15_c01.jpg scan_box=167,822,256,905 size=700x653 on=G03
2026-12-02 12:06:45 UTC  CROP  P16 P16_c01.jpg scan_box=350,822,458,893 size=700x460 on=G03
2026-12-02 12:06:45 UTC  CROP  P17 P17_c01.jpg scan_box=171,1030,264,1115 size=700x640 on=G03
2026-12-02 12:06:45 UTC  CROP  P18 P18_c01.jpg scan_box=352,1030,462,1114 size=700x535 on=G03
2026-12-02 12:06:45 UTC  CROP  P19 P19_c01.jpg scan_box=695,1419,901,1530 size=700x377
2026-12-02 12:06:45 UTC  CROP  P20 P20_c01.jpg scan_box=1384,1396,1623,1521 size=700x366
2026-12-02 12:06:46 UTC  CROP  P22 P22_c01.jpg scan_box=388,1617,534,1675 size=700x278
2026-12-02 12:06:46 UTC  CROP  P27 P27_c01.jpg scan_box=938,2021,1034,2125 size=646x700
2026-12-02 12:06:46 UTC  CROP  P30 P30_c01.jpg scan_box=568,2268,781,2346 size=700x256
2026-12-02 12:06:47 UTC  CROP  P30 P30_c02.jpg scan_box=765,2230,1130,2346 size=700x222
2026-12-02 12:08:46 UTC  READINGS  places=20 letters=40 seen_sha256=3b9dc98c44186c915f193cd5a07269a469a59515f7e482438aa04c670f7404a6
2026-12-02 12:11:02 UTC  CROP  X01 X01_c01.jpg scan_box=1498,273,1652,340 size=700x305 on=G01
2026-12-02 12:17:29 UTC  APPLY  places=20 changed=6 page_sha256=938e9e0fce23bebb6e70c61ae6903ba1442ce92a7a8ea8d3478edbc32d0e99ce answers_sha256=420162659cc6da56e5a86f83389e392ad71bf1b175d4ed607cf52de4722f3a1d unknown_commands=0
2026-12-02 12:17:29 UTC  DONE  all conditions hold
2026-12-02 12:19:12 UTC  DONE  all conditions hold
```
