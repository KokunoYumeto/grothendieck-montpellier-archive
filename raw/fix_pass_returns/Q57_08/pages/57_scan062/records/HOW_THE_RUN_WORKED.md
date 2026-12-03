# How the run worked: Q57_08_57_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_08_57_062

Page: cote 57, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 09:03:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:59:42 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=26
2026-12-03 09:00:32 UTC  CROP  P02 P02_c01.jpg scan_box=1040,109,1441,183 size=700x129
2026-12-03 09:00:33 UTC  CROP  P03 P03_c01.jpg scan_box=1451,106,1642,195 size=700x326 on=page.jpg
2026-12-03 09:00:33 UTC  CROP  P05 P05_c01.jpg scan_box=638,273,1019,353 size=700x147
2026-12-03 09:00:33 UTC  CROP  P05 P05_c02.jpg scan_box=1034,270,1407,351 size=700x152
2026-12-03 09:00:33 UTC  CROP  P06 P06_c01.jpg scan_box=737,480,1080,566 size=700x176
2026-12-03 09:00:33 UTC  CROP  P06 P06_c02.jpg scan_box=766,595,1067,696 size=700x235
2026-12-03 09:00:33 UTC  CROP  P07 P07_c01.jpg scan_box=464,733,1055,826 size=700x110
2026-12-03 09:00:33 UTC  CROP  P08 P08_c01.jpg scan_box=1102,720,1251,811 size=700x428
2026-12-03 09:00:34 UTC  CROP  P09 P09_c01.jpg scan_box=1184,718,1380,810 size=700x329
2026-12-03 09:00:34 UTC  CROP  P10 P10_c01.jpg scan_box=1380,723,1572,811 size=700x321
2026-12-03 09:00:34 UTC  CROP  P11 P11_c01.jpg scan_box=823,841,1346,927 size=700x115
2026-12-03 09:00:34 UTC  CROP  P12 P12_c01.jpg scan_box=1418,837,1621,917 size=700x276
2026-12-03 09:00:34 UTC  CROP  P13 P13_c01.jpg scan_box=924,955,1152,1037 size=700x252
2026-12-03 09:00:34 UTC  CROP  P14 P14_c01.jpg scan_box=1240,964,1609,1038 size=700x140
2026-12-03 09:00:34 UTC  CROP  P15 P15_c01.jpg scan_box=791,1031,1093,1103 size=700x167
2026-12-03 09:00:35 UTC  CROP  P17 P17_c01.jpg scan_box=323,1302,452,1399 size=700x526
2026-12-03 09:00:35 UTC  CROP  P19 P19_c01.jpg scan_box=1164,1240,1577,1361 size=700x205
2026-12-03 09:00:35 UTC  CROP  P21 P21_c01.jpg scan_box=327,1531,562,1610 size=700x235
2026-12-03 09:00:35 UTC  CROP  P22 P22_c01.jpg scan_box=310,1585,892,1726 size=700x170
2026-12-03 09:00:35 UTC  CROP  P27 P27_c01.jpg scan_box=15,2040,206,2140 size=700x366 on=page.jpg
2026-12-03 09:01:46 UTC  READINGS  places=19 letters=38 seen_sha256=a38a0a09168f4de3459b3818bfc6a1d412cc7357195f856e49cdf060852fb15d
2026-12-03 09:02:33 UTC  CROP  P27 P27_c02.jpg scan_box=1114,1573,1520,1668 size=700x164 on=G04
2026-12-03 09:02:34 UTC  CROP  P22 P22_c02.jpg scan_box=486,1640,536,1684 size=700x616
2026-12-03 09:02:34 UTC  CROP  X01 X01_c01.jpg scan_box=535,185,701,248 size=700x266 on=G01
2026-12-03 09:03:41 UTC  APPLY  places=19 changed=4 page_sha256=843fa63b867ab74f30350a4fcd6a21e0a0c545a83526afc9596a21074d760cf6 answers_sha256=89c8272fbd4a0f7db12a1e0c1cf3606cf9d3baf87638a56b5d9f77ff8e339d6d unknown_commands=0
2026-12-03 09:03:42 UTC  DONE  all conditions hold
```
