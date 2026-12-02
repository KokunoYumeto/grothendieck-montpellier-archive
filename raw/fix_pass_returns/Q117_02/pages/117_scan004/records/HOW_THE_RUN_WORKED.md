# How the run worked: Q117_02_117_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_02_117_004

Page: cote 117, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 11 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:09 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=27
2026-12-02 12:21:53 UTC  CROP  P01 P01_c01.jpg scan_box=812,157,911,228 size=700x502
2026-12-02 12:21:53 UTC  CROP  P02 P02_c01.jpg scan_box=744,231,858,307 size=700x467
2026-12-02 12:21:54 UTC  CROP  P03 P03_c01.jpg scan_box=155,310,231,391 size=657x700
2026-12-02 12:21:54 UTC  CROP  P04 P04_c01.jpg scan_box=328,312,612,386 size=700x182
2026-12-02 12:21:54 UTC  CROP  P06 P06_c01.jpg scan_box=1219,580,1670,669 size=700x138
2026-12-02 12:21:55 UTC  CROP  P08 P08_c01.jpg scan_box=771,743,888,838 size=700x568
2026-12-02 12:21:55 UTC  CROP  P10 P10_c01.jpg scan_box=348,1120,809,1198 size=700x118
2026-12-02 12:21:55 UTC  CROP  P11 P11_c01.jpg scan_box=1257,1095,1521,1179 size=700x223
2026-12-02 12:21:56 UTC  CROP  P13 P13_c01.jpg scan_box=344,1318,573,1409 size=700x278
2026-12-02 12:21:56 UTC  CROP  P14 P14_c01.jpg scan_box=926,1258,1201,1349 size=700x232
2026-12-02 12:21:56 UTC  CROP  P19 P19_c01.jpg scan_box=341,1627,575,1731 size=700x311
2026-12-02 12:21:57 UTC  CROP  P20 P20_c01.jpg scan_box=358,1719,833,1809 size=700x133
2026-12-02 12:21:57 UTC  CROP  P21 P21_c01.jpg scan_box=1297,1678,1652,1794 size=700x229
2026-12-02 12:21:57 UTC  CROP  P22 P22_c01.jpg scan_box=279,1786,760,1854 size=700x99
2026-12-02 12:21:58 UTC  CROP  P23 P23_c01.jpg scan_box=197,1823,307,1962 size=554x700
2026-12-02 12:21:58 UTC  CROP  P24 P24_c01.jpg scan_box=780,1810,1207,1907 size=700x159
2026-12-02 12:21:58 UTC  CROP  P25 P25_c01.jpg scan_box=207,1993,326,2134 size=591x700
2026-12-02 12:21:58 UTC  CROP  P31 P31_c01.jpg scan_box=3,833,332,1186 size=652x700
2026-12-02 12:21:58 UTC  CROP  P33 P33_c01.jpg scan_box=12,1787,300,2050 size=700x639 on=G04
2026-12-02 12:21:59 UTC  CROP  P34 P34_c01.jpg scan_box=3,1966,292,2334 size=550x700 on=G04
2026-12-02 12:23:34 UTC  CROP  P31 P31_c02.jpg scan_box=3,737,403,1284 size=512x700 on=page.jpg
2026-12-02 12:23:34 UTC  CROP  P34 P34_c02.jpg scan_box=9,1735,335,2339 size=378x700 on=G04
2026-12-02 12:23:35 UTC  CROP  P07 P07_c01.jpg scan_box=1337,654,1621,727 size=700x180
2026-12-02 12:23:35 UTC  CROP  P09 P09_c01.jpg scan_box=913,742,1197,837 size=700x234
2026-12-02 12:25:01 UTC  READINGS  places=25 letters=50 seen_sha256=f3e0871690ce078522fc7cde0cddc1e9194d2851bddd12777145d45e118680e6
2026-12-02 12:27:06 UTC  CROP  X01 X01_c01.jpg scan_box=483,1326,560,1398 size=700x655 on=G03
2026-12-02 12:28:35 UTC  APPLY  places=25 changed=13 page_sha256=a0bd9b0d4463b3fa28f76f51793d3ccf43a5afdaba2224076fc580d0f70c195e answers_sha256=b1872d194131ceaf6efcfbe528373a4f16a8033803a486e95a1d9739c63bc346 unknown_commands=0
2026-12-02 12:28:35 UTC  DONE  all conditions hold
2026-12-02 12:51:34 UTC  DONE  all conditions hold
```
