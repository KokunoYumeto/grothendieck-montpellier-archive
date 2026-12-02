# How the run worked: Q91_05_91_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_05_91_037

Page: cote 91, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 11 |

Changed without a close-up: X04 (none (M01 x1.00)).

## The log

```
2026-12-02 11:54:49 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=31
2026-12-02 11:57:04 UTC  CROP  P05 P05_c01.jpg scan_box=923,205,1104,260 size=700x213
2026-12-02 11:57:04 UTC  CROP  P08 P08_c01.jpg scan_box=1329,501,1652,578 size=700x167
2026-12-02 11:57:05 UTC  CROP  P08 P08_c02.jpg scan_box=786,550,1344,622 size=700x90
2026-12-02 11:57:05 UTC  CROP  P10 P10_c01.jpg scan_box=352,611,619,702 size=700x239
2026-12-02 11:57:05 UTC  CROP  P12 P12_c01.jpg scan_box=1327,691,1651,782 size=700x197
2026-12-02 11:57:05 UTC  CROP  P13 P13_c01.jpg scan_box=683,772,967,833 size=700x150
2026-12-02 11:57:05 UTC  CROP  P15 P15_c01.jpg scan_box=1282,822,1640,910 size=700x172 on=G03
2026-12-02 11:57:05 UTC  CROP  P19 P19_c01.jpg scan_box=769,1016,920,1104 size=700x408
2026-12-02 11:57:06 UTC  CROP  P22 P22_c01.jpg scan_box=967,1168,1570,1252 size=700x98
2026-12-02 11:57:06 UTC  CROP  P23 P23_c01.jpg scan_box=420,1289,821,1405 size=700x202
2026-12-02 11:57:06 UTC  CROP  P24 P24_c01.jpg scan_box=999,1292,1159,1373 size=700x354
2026-12-02 11:57:06 UTC  CROP  P27 P27_c01.jpg scan_box=1159,1463,1385,1561 size=700x304
2026-12-02 11:57:06 UTC  CROP  P28 P28_c01.jpg scan_box=438,1575,832,1685 size=700x195
2026-12-02 11:57:06 UTC  CROP  P29 P29_c01.jpg scan_box=422,1707,559,1799 size=700x470
2026-12-02 11:57:07 UTC  CROP  P31 P31_c01.jpg scan_box=831,1718,953,1783 size=700x373
2026-12-02 11:57:07 UTC  CROP  P33 P33_c01.jpg scan_box=500,148,653,299 size=700x691 on=G01
2026-12-02 11:57:07 UTC  CROP  P34 P34_c01.jpg scan_box=30,515,343,920 size=541x700 on=page.jpg
2026-12-02 11:57:07 UTC  CROP  P35 P35_c01.jpg scan_box=465,374,778,695 size=683x700 on=page.jpg
2026-12-02 11:57:07 UTC  CROP  P37 P37_c01.jpg scan_box=106,756,439,1081 size=700x683 on=page.jpg
2026-12-02 11:57:08 UTC  CROP  P38 P38_c01.jpg scan_box=7,1095,382,1676 size=452x700 on=page.jpg
2026-12-02 11:57:08 UTC  CROP  P38 P38_c02.jpg scan_box=3,1508,290,1863 size=566x700 on=page.jpg
2026-12-02 11:57:08 UTC  CROP  P39 P39_c01.jpg scan_box=61,1828,309,1978 size=700x423 on=page.jpg
2026-12-02 11:57:08 UTC  CROP  X01 X01_c01.jpg scan_box=141,30,549,538 size=562x700 on=page.jpg
2026-12-02 12:00:08 UTC  READINGS  places=31 letters=56 seen_sha256=3cfb91afb83e7adefad320e8793be6e7569b13393def1c852dc1a4807f8c488b
2026-12-02 12:02:55 UTC  CROP  P34 P34_c02.jpg scan_box=312,320,828,794 size=700x643 on=page.jpg
2026-12-02 12:02:56 UTC  CROP  P35 P35_c02.jpg scan_box=11,481,443,951 size=643x700 on=page.jpg
2026-12-02 12:02:56 UTC  CROP  P28 P28_c02.jpg scan_box=206,1565,370,1692 size=700x542 on=page.jpg
2026-12-02 12:02:56 UTC  CROP  X01 X01_c02.jpg scan_box=133,420,572,580 size=700x255 on=page.jpg
2026-12-02 12:02:56 UTC  CROP  X02 X02_c01.jpg scan_box=95,756,252,924 size=654x700 on=page.jpg
2026-12-02 12:02:57 UTC  CROP  X03 X03_c01.jpg scan_box=435,1878,1057,2005 size=700x143 on=page.jpg
2026-12-02 12:02:57 UTC  CROP  X03 X03_c02.jpg scan_box=1003,1878,1668,2005 size=700x134 on=page.jpg
2026-12-02 12:02:57 UTC  CROP  P08 P08_c03.jpg scan_box=1332,481,1665,616 size=700x284
2026-12-02 12:02:57 UTC  CROP  P24 P24_c02.jpg scan_box=910,1413,1106,1469 size=700x200 on=G04
2026-12-02 12:05:16 UTC  CROP  P28 P28_c03.jpg scan_box=335,1588,408,1692 size=491x700 on=page.jpg
2026-12-02 12:10:32 UTC  APPLY  places=31 changed=19 page_sha256=c06745463cc90f257b8ec7f782c1661f1283396c0a2443a62c7428aba268023b answers_sha256=62509ee5e5b72b0f0e8a5d4efb235d0abe4b4b925ffcd36f75fc8ea22d5994d5 unknown_commands=0
2026-12-02 12:10:32 UTC  DONE  all conditions hold
2026-12-02 12:18:08 UTC  DONE  all conditions hold
```
