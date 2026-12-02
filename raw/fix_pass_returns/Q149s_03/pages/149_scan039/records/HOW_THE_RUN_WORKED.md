# How the run worked: Q149s_03_149_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_03_149_039

Page: cote 149, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:36:06 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=34
2026-12-02 15:37:34 UTC  CROP  P05 P05_c01.jpg scan_box=467,392,705,477 size=700x250
2026-12-02 15:37:34 UTC  CROP  P13 P13_c01.jpg scan_box=530,948,629,1030 size=700x580
2026-12-02 15:37:34 UTC  CROP  P15 P15_c01.jpg scan_box=1105,993,1463,1102 size=700x213
2026-12-02 15:37:34 UTC  CROP  P17 P17_c01.jpg scan_box=997,1246,1085,1336 size=684x700
2026-12-02 15:37:35 UTC  CROP  P18 P18_c01.jpg scan_box=1241,1234,1348,1328 size=700x615
2026-12-02 15:37:35 UTC  CROP  P19 P19_c01.jpg scan_box=243,1468,535,1588 size=700x288 on=page.jpg
2026-12-02 15:37:35 UTC  CROP  P21 P21_c01.jpg scan_box=686,1573,1020,1672 size=700x207
2026-12-02 15:37:35 UTC  CROP  P22 P22_c01.jpg scan_box=1030,1650,1284,1747 size=700x267
2026-12-02 15:37:35 UTC  CROP  P26 P26_c01.jpg scan_box=313,1909,421,1997 size=700x570
2026-12-02 15:37:35 UTC  CROP  P27 P27_c01.jpg scan_box=587,1917,733,1998 size=700x388
2026-12-02 15:37:36 UTC  CROP  P30 P30_c01.jpg scan_box=1201,1969,1598,2043 size=700x130
2026-12-02 15:37:36 UTC  CROP  P31 P31_c01.jpg scan_box=1369,2031,1532,2112 size=700x348
2026-12-02 15:37:36 UTC  CROP  X01 X01_c01.jpg scan_box=1316,260,1423,327 size=700x438 on=G01
2026-12-02 15:38:46 UTC  CROP  P05 P05_c02.jpg scan_box=589,384,986,465 size=700x143
2026-12-02 15:38:46 UTC  CROP  P20 P20_c01.jpg scan_box=303,1512,427,1584 size=700x406 on=page.jpg
2026-12-02 15:38:46 UTC  CROP  P22 P22_c02.jpg scan_box=704,1670,809,1775 size=700x700
2026-12-02 15:38:47 UTC  CROP  P29 P29_c01.jpg scan_box=488,2008,710,2092 size=700x265
2026-12-02 15:38:47 UTC  CROP  P32 P32_c01.jpg scan_box=320,2276,475,2330 size=700x244
2026-12-02 15:38:47 UTC  CROP  P33 P33_c01.jpg scan_box=727,2255,811,2311 size=700x467
2026-12-02 15:38:47 UTC  CROP  P36 P36_c01.jpg scan_box=455,27,497,81 size=544x700 on=G01
2026-12-02 15:39:11 UTC  CROP  P36 P36_c02.jpg scan_box=765,28,833,85 size=700x587 on=G01
2026-12-02 15:40:09 UTC  READINGS  places=21 letters=39 seen_sha256=f589161cad9b72e8118554d7181013a52ea6ca8ed775c2d2088c0473ae602acb
2026-12-02 15:40:58 UTC  CROP  P21 P21_c02.jpg scan_box=874,1569,960,1654 size=700x692
2026-12-02 15:40:58 UTC  CROP  X02 X02_c01.jpg scan_box=491,68,632,133 size=700x323 on=G01
2026-12-02 15:40:59 UTC  CROP  X03 X03_c01.jpg scan_box=1156,145,1289,223 size=700x411 on=G01
2026-12-02 15:43:11 UTC  APPLY  places=21 changed=9 page_sha256=ad53cc00006ed2ed9dd0127f3cd156ec9751b0414b6be9c9b37ec46008f2c36f answers_sha256=e7137fabe26c7973b4a9b4c2538d3d4a9fd8c138a3fa633210bf334cbdbc8790 unknown_commands=0
2026-12-02 15:43:11 UTC  DONE  all conditions hold
```
