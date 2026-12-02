# How the run worked: Q156x4s_07_156-4_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_07_156-4_062

Page: cote 156-4, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 5 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 2 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: P02 (none (G01 x0.93)), P03 (none (G01 x0.93)).

## The log

```
2026-12-02 15:53:15 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=24
2026-12-02 15:54:53 UTC  CROP  P01 P01_c01.jpg scan_box=328,151,459,215 size=700x342
2026-12-02 15:54:54 UTC  CROP  P05 P05_c01.jpg scan_box=1293,465,1527,577 size=700x335
2026-12-02 15:54:54 UTC  CROP  P07 P07_c01.jpg scan_box=231,580,395,645 size=700x277
2026-12-02 15:54:54 UTC  CROP  P08 P08_c01.jpg scan_box=1075,574,1345,674 size=700x259
2026-12-02 15:54:54 UTC  CROP  P09 P09_c01.jpg scan_box=552,660,764,753 size=700x307
2026-12-02 15:54:54 UTC  CROP  P11 P11_c01.jpg scan_box=1341,893,1644,992 size=700x229
2026-12-02 15:54:54 UTC  CROP  P11 P11_c02.jpg scan_box=918,903,1208,986 size=700x200
2026-12-02 15:54:54 UTC  CROP  P12 P12_c01.jpg scan_box=1049,993,1448,1102 size=700x191
2026-12-02 15:54:55 UTC  CROP  P14 P14_c01.jpg scan_box=968,1456,1269,1551 size=700x221
2026-12-02 15:54:55 UTC  CROP  P15 P15_c01.jpg scan_box=683,1567,1266,1691 size=700x149
2026-12-02 15:54:55 UTC  CROP  P15 P15_c02.jpg scan_box=762,1509,1258,1587 size=700x110
2026-12-02 15:54:55 UTC  CROP  P18 P18_c01.jpg scan_box=519,1983,1214,2073 size=700x91
2026-12-02 15:54:55 UTC  CROP  P18 P18_c02.jpg scan_box=1153,2011,1612,2110 size=700x151
2026-12-02 15:54:55 UTC  CROP  P19 P19_c01.jpg scan_box=243,2119,608,2262 size=700x274
2026-12-02 15:54:55 UTC  CROP  P20 P20_c01.jpg scan_box=650,2143,959,2239 size=700x217
2026-12-02 15:54:56 UTC  CROP  P21 P21_c01.jpg scan_box=982,2143,1427,2232 size=700x140
2026-12-02 15:54:56 UTC  CROP  P23 P23_c01.jpg scan_box=1234,2280,1345,2348 size=700x429
2026-12-02 15:54:56 UTC  CROP  P24 P24_c01.jpg scan_box=1387,2275,1500,2348 size=700x452
2026-12-02 15:54:56 UTC  CROP  P25 P25_c01.jpg scan_box=39,1091,1034,1602 size=700x359 on=G03
2026-12-02 15:54:56 UTC  CROP  P26 P26_c01.jpg scan_box=1289,1451,1623,1605 size=700x323 on=G03
2026-12-02 15:54:56 UTC  CROP  P27 P27_c01.jpg scan_box=6,1634,575,2209 size=693x700 on=G04
2026-12-02 15:54:56 UTC  CROP  X01 X01_c01.jpg scan_box=784,1737,975,1847 size=700x403 on=G04
2026-12-02 15:54:57 UTC  CROP  X02 X02_c01.jpg scan_box=1252,2231,1579,2299 size=700x146 on=G04
2026-12-02 15:55:27 UTC  CROP  P25 P25_c02.jpg scan_box=405,1125,1025,1398 size=700x308 on=G03
2026-12-02 15:57:54 UTC  READINGS  places=22 letters=28 seen_sha256=810e463ef8444b7813860b54a9a8363c5cfa3249f16744cb2fad0bc6f43e7168
2026-12-02 16:00:51 UTC  CROP  X03 X03_c01.jpg scan_box=1250,304,1424,397 size=700x374 on=G01
2026-12-02 16:03:43 UTC  APPLY  places=22 changed=14 page_sha256=a3fd333d8e79f398b3c4c440ae8682e8fa487a54b5fa48f891aee1d7dcfbb243 answers_sha256=7ec86440cd9df6a9c3fc9f34118b3a04377a00b95d18fa8a6e4eac0dba6c35ea unknown_commands=0
2026-12-02 16:03:43 UTC  DONE  all conditions hold
```
