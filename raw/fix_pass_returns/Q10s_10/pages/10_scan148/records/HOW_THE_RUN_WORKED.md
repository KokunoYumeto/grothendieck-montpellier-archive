# How the run worked: Q10s_10_10_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_10_10_148

Page: cote 10, scan 148. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 16 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:57 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=24
2026-12-02 15:54:48 UTC  CROP  P01 P01_c01.jpg scan_box=312,53,415,121 size=700x462
2026-12-02 15:54:48 UTC  CROP  P02 P02_c01.jpg scan_box=535,315,841,379 size=700x146
2026-12-02 15:54:49 UTC  CROP  P03 P03_c01.jpg scan_box=341,530,499,593 size=700x279
2026-12-02 15:54:49 UTC  CROP  P04 P04_c01.jpg scan_box=540,529,643,589 size=700x408
2026-12-02 15:54:49 UTC  CROP  P05 P05_c01.jpg scan_box=633,523,735,585 size=700x425
2026-12-02 15:54:49 UTC  CROP  P06 P06_c01.jpg scan_box=561,589,1028,665 size=700x114
2026-12-02 15:54:49 UTC  CROP  P06 P06_c02.jpg scan_box=1104,550,1394,674 size=700x299
2026-12-02 15:54:49 UTC  CROP  P07 P07_c01.jpg scan_box=502,711,740,769 size=700x171
2026-12-02 15:54:49 UTC  CROP  P08 P08_c01.jpg scan_box=842,753,1222,826 size=700x134
2026-12-02 15:54:50 UTC  CROP  P08 P08_c02.jpg scan_box=1258,738,1632,819 size=700x152
2026-12-02 15:54:50 UTC  CROP  P12 P12_c01.jpg scan_box=1325,989,1420,1052 size=700x464
2026-12-02 15:54:50 UTC  CROP  P13 P13_c01.jpg scan_box=600,1091,779,1178 size=700x340
2026-12-02 15:54:50 UTC  CROP  P13 P13_c02.jpg scan_box=985,1061,1148,1201 size=700x601
2026-12-02 15:54:50 UTC  CROP  P14 P14_c01.jpg scan_box=1359,1210,1476,1270 size=700x359
2026-12-02 15:54:50 UTC  CROP  P15 P15_c01.jpg scan_box=1481,1215,1611,1277 size=700x334
2026-12-02 15:54:50 UTC  CROP  P16 P16_c01.jpg scan_box=933,1302,1148,1378 size=700x247
2026-12-02 15:54:51 UTC  CROP  P17 P17_c01.jpg scan_box=1129,1388,1310,1453 size=700x251
2026-12-02 15:54:51 UTC  CROP  P18 P18_c01.jpg scan_box=588,1479,750,1537 size=700x251
2026-12-02 15:54:51 UTC  CROP  P19 P19_c01.jpg scan_box=829,1534,1315,1653 size=700x171
2026-12-02 15:54:51 UTC  CROP  P19 P19_c02.jpg scan_box=902,1644,997,1722 size=700x575
2026-12-02 15:54:51 UTC  CROP  P20 P20_c01.jpg scan_box=556,1793,791,1864 size=700x211
2026-12-02 15:54:51 UTC  CROP  P21 P21_c01.jpg scan_box=1394,1805,1601,1869 size=700x216
2026-12-02 15:54:52 UTC  CROP  P22 P22_c01.jpg scan_box=602,1866,987,1939 size=700x133
2026-12-02 15:54:52 UTC  CROP  P23 P23_c01.jpg scan_box=386,1985,479,2051 size=700x497
2026-12-02 15:54:52 UTC  CROP  P23 P23_c02.jpg scan_box=858,1991,1159,2063 size=700x167
2026-12-02 15:54:52 UTC  CROP  P24 P24_c01.jpg scan_box=376,2054,554,2130 size=700x299
2026-12-02 15:55:38 UTC  CROP  P11 P11_c01.jpg scan_box=980,870,1285,984 size=700x262 on=G03
2026-12-02 15:55:38 UTC  CROP  X01 X01_c01.jpg scan_box=1435,991,1609,1058 size=700x270 on=G04
2026-12-02 15:56:32 UTC  READINGS  places=22 letters=23 seen_sha256=583eec80e5a843475328de0023c27c1b1761eb978305d5fe828eb6a087ff5b6d
2026-12-02 15:58:36 UTC  CROP  X02 X02_c01.jpg scan_box=702,694,1107,793 size=700x171 on=G03
2026-12-02 15:58:36 UTC  CROP-REFUSED  X02 used=29 cap=27
2026-12-02 16:01:49 UTC  APPLY  places=22 changed=19 page_sha256=eb1d6f0343d8efd4c7107c91db5f8982f48729f5a811ded33bbd821bdf2bbb76 answers_sha256=a83eb62f2b6d4fdda1c4b6caa2c8656892234c138a622095d22125c899ae5e2e unknown_commands=0
2026-12-02 16:01:49 UTC  DONE  all conditions hold
2026-12-02 16:03:00 UTC  DONE  all conditions hold
```
