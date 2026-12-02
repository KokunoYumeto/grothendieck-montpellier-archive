# How the run worked: Q19_09_19_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_09_19_049

Page: cote 19, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 5 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:50 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=31
2026-12-02 11:48:15 UTC  CROP  P01 P01_c01.jpg scan_box=253,168,454,265 size=700x338
2026-12-02 11:48:15 UTC  CROP  P03 P03_c01.jpg scan_box=943,560,1040,619 size=700x426
2026-12-02 11:48:15 UTC  CROP  P04 P04_c01.jpg scan_box=1147,692,1406,781 size=700x241
2026-12-02 11:48:16 UTC  CROP  P05 P05_c01.jpg scan_box=288,821,680,904 size=700x148
2026-12-02 11:48:16 UTC  CROP  P06 P06_c01.jpg scan_box=582,897,1061,994 size=700x142
2026-12-02 11:48:16 UTC  CROP  P07 P07_c01.jpg scan_box=1129,969,1261,1038 size=700x366
2026-12-02 11:48:16 UTC  CROP  P08 P08_c01.jpg scan_box=883,1069,1003,1133 size=700x373
2026-12-02 11:48:16 UTC  CROP  P09 P09_c01.jpg scan_box=1110,1064,1179,1120 size=700x568
2026-12-02 11:48:16 UTC  CROP  P10 P10_c01.jpg scan_box=1166,1008,1373,1088 size=700x271
2026-12-02 11:48:17 UTC  CROP  P13 P13_c01.jpg scan_box=294,1262,613,1343 size=700x178
2026-12-02 11:48:17 UTC  CROP  P14 P14_c01.jpg scan_box=161,1362,355,1420 size=700x209
2026-12-02 11:48:17 UTC  CROP  P15 P15_c01.jpg scan_box=566,1349,661,1407 size=700x427
2026-12-02 11:48:17 UTC  CROP  P19 P19_c01.jpg scan_box=161,1628,355,1683 size=700x198
2026-12-02 11:48:17 UTC  CROP  P21 P21_c01.jpg scan_box=751,1670,823,1730 size=700x583
2026-12-02 11:48:17 UTC  CROP  P22 P22_c01.jpg scan_box=1112,1648,1321,1724 size=700x255
2026-12-02 11:48:18 UTC  CROP  P23 P23_c01.jpg scan_box=505,1744,919,1830 size=700x145
2026-12-02 11:48:18 UTC  CROP  P24 P24_c01.jpg scan_box=979,1797,1176,1866 size=700x245
2026-12-02 11:48:18 UTC  CROP  P27 P27_c01.jpg scan_box=842,1929,1129,2005 size=700x185
2026-12-02 11:48:18 UTC  CROP  P28 P28_c01.jpg scan_box=1283,1913,1397,1988 size=700x461
2026-12-02 11:48:19 UTC  CROP  P30 P30_c01.jpg scan_box=523,2010,682,2071 size=700x269
2026-12-02 11:48:19 UTC  CROP  P31 P31_c01.jpg scan_box=1314,1985,1414,2057 size=700x504
2026-12-02 11:48:19 UTC  CROP  P32 P32_c01.jpg scan_box=30,179,244,625 size=336x700 on=page.jpg
2026-12-02 11:49:58 UTC  CROP  P06 P06_c02.jpg scan_box=702,916,784,984 size=700x580
2026-12-02 11:49:58 UTC  CROP  X01 X01_c01.jpg scan_box=494,1953,557,2015 size=700x689 on=G05
2026-12-02 11:49:58 UTC  CROP  P12 P12_c01.jpg scan_box=1458,1124,1533,1193 size=700x644 on=G03
2026-12-02 11:51:24 UTC  READINGS  places=22 letters=42 seen_sha256=6fd219778f18aa72104ae8c043a8a8464a8cff3e251b794c313ac5c3f49ec3d3
2026-12-02 11:53:51 UTC  CROP  P17 P17_c01.jpg scan_box=1387,1332,1500,1391 size=700x365 on=G04
2026-12-02 11:56:45 UTC  APPLY  places=22 changed=10 page_sha256=590cd2de2b2576f7d19c845b1455ed579fa9f4def435495bdf68b7f1fea8e876 answers_sha256=488c519b926fa42f317ad677631cf59747b158df8653c8f5da5e402bf11a839a unknown_commands=0
2026-12-02 11:56:45 UTC  DONE  all conditions hold
2026-12-02 12:09:37 UTC  APPLY  places=22 changed=10 page_sha256=590cd2de2b2576f7d19c845b1455ed579fa9f4def435495bdf68b7f1fea8e876 answers_sha256=d7068a44a343779c676303485c92be2ebe05924ba64dd7b3f407ec9b1662a898 unknown_commands=0
2026-12-02 12:09:37 UTC  DONE  all conditions hold
2026-12-02 12:10:27 UTC  DONE  all conditions hold
```
