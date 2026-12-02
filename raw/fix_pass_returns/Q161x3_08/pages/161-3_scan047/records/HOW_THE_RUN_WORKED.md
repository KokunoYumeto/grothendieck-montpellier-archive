# How the run worked: Q161x3_08_161-3_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_08_161-3_047

Page: cote 161-3, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:03 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=26
2026-12-02 08:38:06 UTC  CROP  P01 P01_c01.jpg scan_box=832,95,959,180 size=700x469
2026-12-02 08:38:06 UTC  CROP  P02 P02_c01.jpg scan_box=917,30,1114,158 size=700x455
2026-12-02 08:38:06 UTC  CROP  P03 P03_c01.jpg scan_box=368,183,591,260 size=700x242
2026-12-02 08:38:06 UTC  CROP  P04 P04_c01.jpg scan_box=1080,227,1334,295 size=700x187
2026-12-02 08:38:06 UTC  CROP  P05 P05_c01.jpg scan_box=1089,268,1212,327 size=700x336
2026-12-02 08:38:06 UTC  CROP  P06 P06_c01.jpg scan_box=1403,263,1587,324 size=700x232
2026-12-02 08:38:06 UTC  CROP  P09 P09_c01.jpg scan_box=1292,452,1498,516 size=700x217
2026-12-02 08:38:07 UTC  CROP  P10 P10_c01.jpg scan_box=360,561,598,656 size=700x279
2026-12-02 08:38:07 UTC  CROP  P13 P13_c01.jpg scan_box=407,668,667,736 size=700x183
2026-12-02 08:38:07 UTC  CROP  P14 P14_c01.jpg scan_box=919,656,1160,749 size=700x270
2026-12-02 08:38:07 UTC  CROP  P15 P15_c01.jpg scan_box=1487,657,1632,728 size=700x343
2026-12-02 08:38:07 UTC  CROP  P16 P16_c01.jpg scan_box=397,743,663,818 size=700x197
2026-12-02 08:38:08 UTC  CROP  P18 P18_c01.jpg scan_box=1047,750,1319,823 size=700x188
2026-12-02 08:38:08 UTC  CROP  P19 P19_c01.jpg scan_box=825,948,1143,1011 size=700x139
2026-12-02 08:38:08 UTC  CROP  P19 P19_c02.jpg scan_box=641,828,844,948 size=700x414
2026-12-02 08:38:08 UTC  CROP  P20 P20_c01.jpg scan_box=543,1006,622,1078 size=700x638
2026-12-02 08:38:08 UTC  CROP  P24 P24_c01.jpg scan_box=505,1171,618,1213 size=700x260
2026-12-02 08:38:09 UTC  CROP  P25 P25_c01.jpg scan_box=1058,1221,1446,1306 size=700x153
2026-12-02 08:38:09 UTC  CROP  P25 P25_c02.jpg scan_box=1428,1282,1657,1369 size=700x266
2026-12-02 08:38:09 UTC  CROP  P26 P26_c01.jpg scan_box=800,1307,1033,1411 size=700x312
2026-12-02 08:38:09 UTC  CROP  P27 P27_c01.jpg scan_box=19,728,290,1115 size=490x700
2026-12-02 08:38:10 UTC  CROP  P28 P28_c01.jpg scan_box=1406,776,1660,991 size=700x593 on=G03
2026-12-02 08:39:28 UTC  READINGS  places=22 letters=44 seen_sha256=a5d4c9fd1e45447f9221d766cf2b8f76f7436d854163051fcecf573b313fec13
2026-12-02 08:40:44 UTC  CROP  P19 P19_c03.jpg scan_box=1120,872,1347,940 size=700x210
2026-12-02 08:40:45 UTC  CROP  P02 P02_c02.jpg scan_box=1028,105,1362,182 size=700x161
2026-12-02 08:42:09 UTC  APPLY  places=22 changed=6 page_sha256=26a15421d40296abd5387ec51319a1845c004f192077fd5c0af84648f9f3fd25 answers_sha256=bea17dac9276591075352789f0cd47cefd0d0288479101bdf0e86b3e778d2b4a unknown_commands=0
2026-12-02 08:42:09 UTC  DONE  all conditions hold
2026-12-02 08:59:31 UTC  DONE  all conditions hold
```
