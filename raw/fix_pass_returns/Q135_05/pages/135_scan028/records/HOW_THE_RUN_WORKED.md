# How the run worked: Q135_05_135_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_05_135_028

Page: cote 135, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:27 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=26
2026-12-02 11:39:47 UTC  CROP  P01 P01_c01.jpg scan_box=180,9,453,55 size=700x118
2026-12-02 11:39:48 UTC  CROP  P02 P02_c01.jpg scan_box=273,40,359,99 size=700x480
2026-12-02 11:39:48 UTC  CROP  P03 P03_c01.jpg scan_box=645,14,770,108 size=700x526
2026-12-02 11:39:48 UTC  CROP  P04 P04_c01.jpg scan_box=806,56,1065,125 size=700x186
2026-12-02 11:39:48 UTC  CROP  P06 P06_c01.jpg scan_box=1538,215,1612,267 size=700x492
2026-12-02 11:39:48 UTC  CROP  P07 P07_c01.jpg scan_box=256,296,426,343 size=700x194
2026-12-02 11:39:49 UTC  CROP  P08 P08_c01.jpg scan_box=1455,273,1647,343 size=700x255
2026-12-02 11:39:49 UTC  CROP  P09 P09_c01.jpg scan_box=331,334,578,419 size=700x241
2026-12-02 11:39:49 UTC  CROP  P10 P10_c01.jpg scan_box=1189,369,1271,429 size=700x512
2026-12-02 11:39:49 UTC  CROP  P11 P11_c01.jpg scan_box=873,597,1083,670 size=700x243
2026-12-02 11:39:49 UTC  CROP  P12 P12_c01.jpg scan_box=1154,609,1265,677 size=700x429
2026-12-02 11:39:49 UTC  CROP  P13 P13_c01.jpg scan_box=438,715,512,769 size=700x511
2026-12-02 11:39:50 UTC  CROP  P14 P14_c01.jpg scan_box=1383,667,1450,722 size=700x575
2026-12-02 11:39:50 UTC  CROP  P15 P15_c01.jpg scan_box=769,796,844,842 size=700x429
2026-12-02 11:39:50 UTC  CROP  P16 P16_c01.jpg scan_box=825,839,904,923 size=658x700
2026-12-02 11:39:50 UTC  CROP  P16 P16_c02.jpg scan_box=1029,874,1097,937 size=700x649
2026-12-02 11:39:51 UTC  CROP  P17 P17_c01.jpg scan_box=1109,960,1255,1012 size=700x249
2026-12-02 11:39:51 UTC  CROP  P18 P18_c01.jpg scan_box=868,1044,966,1108 size=700x457
2026-12-02 11:39:51 UTC  CROP  P19 P19_c01.jpg scan_box=265,1113,390,1171 size=700x325
2026-12-02 11:39:51 UTC  CROP  P20 P20_c01.jpg scan_box=248,1231,313,1310 size=576x700
2026-12-02 11:39:51 UTC  CROP  P21 P21_c01.jpg scan_box=391,1308,606,1367 size=700x192
2026-12-02 11:39:51 UTC  CROP  P22 P22_c01.jpg scan_box=1474,1449,1651,1504 size=700x218
2026-12-02 11:39:52 UTC  CROP  P23 P23_c01.jpg scan_box=1348,1533,1657,1596 size=700x143
2026-12-02 11:39:52 UTC  CROP  P24 P24_c01.jpg scan_box=807,1977,1059,2051 size=700x206
2026-12-02 11:39:52 UTC  CROP  P25 P25_c01.jpg scan_box=845,2115,908,2151 size=700x400
2026-12-02 11:39:52 UTC  CROP  P26 P26_c01.jpg scan_box=1472,2130,1644,2223 size=700x378
2026-12-02 11:41:16 UTC  READINGS  places=26 letters=52 seen_sha256=55429520d6b98665a97d8f02e090a4454f9120701cb36a37f706fcb22534f25a
2026-12-02 11:42:22 UTC  CROP  X01 X01_c01.jpg scan_box=640,1546,767,1597 size=700x281 on=G05
2026-12-02 11:42:40 UTC  CROP  X01 X01_c02.jpg scan_box=482,1389,601,1438 size=700x288 on=G05
2026-12-02 11:44:09 UTC  APPLY  places=26 changed=8 page_sha256=cf6fecd56e67cc5568df02b15068905b6ca2a64d84199ee0b8b331bd5963c306 answers_sha256=7f202965421a114774391d36d98c5f8d5f419a4b7c0944bf13a32aabc0eb4551 unknown_commands=0
2026-12-02 11:44:09 UTC  DONE  all conditions hold
2026-12-02 12:03:09 UTC  DONE  all conditions hold
2026-12-02 12:04:03 UTC  DONE  all conditions hold
```
