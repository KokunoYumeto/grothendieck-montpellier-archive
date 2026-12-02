# How the run worked: Q14_02_14_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_02_14_052

Page: cote 14, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:42 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-02 12:11:33 UTC  CROP  P02 P02_c01.jpg scan_box=490,300,766,379 size=700x200
2026-12-02 12:11:33 UTC  CROP  P05 P05_c01.jpg scan_box=1110,441,1313,511 size=700x241
2026-12-02 12:11:34 UTC  CROP  P07 P07_c01.jpg scan_box=221,869,306,938 size=700x568
2026-12-02 12:11:35 UTC  CROP  P09 P09_c01.jpg scan_box=880,835,1081,905 size=700x244
2026-12-02 12:11:35 UTC  CROP  P10 P10_c01.jpg scan_box=1389,803,1663,878 size=700x192
2026-12-02 12:11:36 UTC  CROP  P11 P11_c01.jpg scan_box=540,1047,1172,1152 size=700x116
2026-12-02 12:11:36 UTC  CROP  P13 P13_c01.jpg scan_box=898,1116,1102,1192 size=700x261
2026-12-02 12:11:37 UTC  CROP  P15 P15_c01.jpg scan_box=594,1162,1094,1271 size=700x153
2026-12-02 12:11:37 UTC  CROP  P16 P16_c01.jpg scan_box=393,1314,587,1392 size=700x281
2026-12-02 12:11:38 UTC  CROP  P18 P18_c01.jpg scan_box=891,1279,1196,1372 size=700x213
2026-12-02 12:11:38 UTC  CROP  P19 P19_c01.jpg scan_box=1109,1266,1686,1365 size=700x120
2026-12-02 12:11:39 UTC  CROP  P20 P20_c01.jpg scan_box=1130,1575,1542,1682 size=700x182
2026-12-02 12:11:40 UTC  CROP  P22 P22_c01.jpg scan_box=598,1823,756,1924 size=700x447
2026-12-02 12:11:40 UTC  CROP  P23 P23_c01.jpg scan_box=212,1950,349,2014 size=700x327
2026-12-02 12:11:41 UTC  CROP  P24 P24_c01.jpg scan_box=517,1932,590,2001 size=700x662
2026-12-02 12:11:41 UTC  CROP  P25 P25_c01.jpg scan_box=865,1916,1008,1981 size=700x318
2026-12-02 12:11:42 UTC  CROP  P26 P26_c01.jpg scan_box=932,2009,1320,2086 size=700x139
2026-12-02 12:13:22 UTC  READINGS  places=20 letters=38 seen_sha256=cf31e1e68f37a1c10729e61402500fdf09db40653309d38aa3811319d93cd7cd
2026-12-02 12:14:53 UTC  CROP  P21 P21_c01.jpg scan_box=873,1720,1060,1803 size=700x311
2026-12-02 12:14:54 UTC  CROP  X01 X01_c01.jpg scan_box=471,1644,787,1712 size=700x151 on=G04
2026-12-02 12:16:25 UTC  APPLY  places=20 changed=13 page_sha256=9c75a9e48c7502500a2c011bbb4a0e615f52905b689c1e0809cf48fe62ee7d71 answers_sha256=5d4fd7eced8eabc29a1b28636af2f878b53bb643ab7b38b6bb806f40630901ea unknown_commands=0
2026-12-02 12:16:26 UTC  DONE  all conditions hold
2026-12-02 12:48:09 UTC  DONE  all conditions hold
```
