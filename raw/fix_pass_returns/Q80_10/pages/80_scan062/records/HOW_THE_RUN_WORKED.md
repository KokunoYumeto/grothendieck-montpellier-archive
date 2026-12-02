# How the run worked: Q80_10_80_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_10_80_062

Page: cote 80, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 13:38:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:05 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=27
2026-12-02 13:07:39 UTC  CROP  P02 P02_c01.jpg scan_box=482,257,573,352 size=671x700 on=G01
2026-12-02 13:07:39 UTC  CROP  P03 P03_c01.jpg scan_box=1384,219,1639,347 size=700x351 on=G01
2026-12-02 13:07:39 UTC  CROP  P06 P06_c01.jpg scan_box=250,606,370,662 size=700x327 on=G02
2026-12-02 13:07:39 UTC  CROP  P08 P08_c01.jpg scan_box=1094,801,1527,872 size=700x115 on=G02
2026-12-02 13:07:40 UTC  CROP  P09 P09_c01.jpg scan_box=482,1083,629,1155 size=700x343 on=G03
2026-12-02 13:07:40 UTC  CROP  P13 P13_c01.jpg scan_box=1293,1499,1564,1590 size=700x235 on=G03
2026-12-02 13:07:40 UTC  CROP  P15 P15_c01.jpg scan_box=1301,1720,1662,1804 size=700x163 on=G05
2026-12-02 13:07:40 UTC  CROP  P15 P15_c02.jpg scan_box=1344,1801,1633,1895 size=700x228 on=G05
2026-12-02 13:07:41 UTC  CROP  P16 P16_c01.jpg scan_box=300,1886,596,1981 size=700x225 on=G04
2026-12-02 13:07:41 UTC  CROP  P18 P18_c01.jpg scan_box=1383,1960,1606,2027 size=700x210 on=G05
2026-12-02 13:07:41 UTC  CROP  P19 P19_c01.jpg scan_box=535,2052,609,2097 size=700x426 on=G05
2026-12-02 13:07:42 UTC  CROP  P22 P22_c01.jpg scan_box=1068,2028,1366,2084 size=700x132 on=G05
2026-12-02 13:07:42 UTC  CROP  P23 P23_c01.jpg scan_box=1405,2013,1530,2074 size=700x342 on=G05
2026-12-02 13:07:42 UTC  CROP  P28 P28_c01.jpg scan_box=20,16,504,492 size=700x688 on=page.jpg
2026-12-02 13:07:42 UTC  CROP  P28 P28_c02.jpg scan_box=20,436,364,868 size=557x700 on=page.jpg
2026-12-02 13:11:15 UTC  CROP  P28 P28_c03.jpg scan_box=184,4,580,344 size=700x601 on=page.jpg
2026-12-02 13:13:24 UTC  READINGS  places=14 letters=28 seen_sha256=54817aaa3c4dca50d13436766d08a85582f1a3b62661333068f6a5032267dd15
2026-12-02 13:15:55 UTC  CROP  P09 P09_c02.jpg scan_box=318,1089,668,1212 size=700x246 on=G03
2026-12-02 13:15:55 UTC  CROP  P22 P22_c02.jpg scan_box=960,2021,1418,2081 size=700x92 on=G05
2026-12-02 13:17:36 UTC  APPLY  places=14 changed=4 page_sha256=a95e288ce64e112107a9b802b7671c636db75c62cb419ad8e334b1448677054d answers_sha256=d67c09b93c2d71000c08f95a29273daba5b1bb42b2d81f6d937773b12439d0eb unknown_commands=0
2026-12-02 13:17:36 UTC  DONE  all conditions hold
2026-12-02 13:38:08 UTC  DONE  all conditions hold
```
