# How the run worked: Q93_32_93_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_32_93_127

Page: cote 93, scan 127. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:56 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=42
2026-12-02 08:48:47 UTC  CROP  P01 P01_c01.jpg scan_box=563,21,1158,134 size=700x133
2026-12-02 08:48:47 UTC  CROP  P01 P01_c02.jpg scan_box=1159,19,1456,135 size=700x273
2026-12-02 08:48:47 UTC  CROP  P02 P02_c01.jpg scan_box=1183,127,1300,189 size=700x371
2026-12-02 08:48:48 UTC  CROP  P04 P04_c01.jpg scan_box=252,174,819,252 size=700x96
2026-12-02 08:48:48 UTC  CROP  P05 P05_c01.jpg scan_box=1065,174,1493,242 size=700x111
2026-12-02 08:48:48 UTC  CROP  P07 P07_c01.jpg scan_box=807,353,936,416 size=700x342
2026-12-02 08:48:48 UTC  CROP  P08 P08_c01.jpg scan_box=949,353,1115,418 size=700x274
2026-12-02 08:48:48 UTC  CROP  P09 P09_c01.jpg scan_box=561,505,861,596 size=700x212
2026-12-02 08:48:48 UTC  CROP  P09 P09_c02.jpg scan_box=965,507,1272,599 size=700x210
2026-12-02 08:48:49 UTC  CROP  P10 P10_c01.jpg scan_box=1226,592,1349,647 size=700x313
2026-12-02 08:48:49 UTC  CROP  P11 P11_c01.jpg scan_box=281,648,378,713 size=700x469
2026-12-02 08:48:49 UTC  CROP  P12 P12_c01.jpg scan_box=786,690,895,748 size=700x372
2026-12-02 08:48:49 UTC  CROP  P13 P13_c01.jpg scan_box=283,788,360,840 size=700x473
2026-12-02 08:48:49 UTC  CROP  P14 P14_c01.jpg scan_box=1109,787,1421,857 size=700x157
2026-12-02 08:48:50 UTC  CROP  P15 P15_c01.jpg scan_box=365,821,464,885 size=700x453
2026-12-02 08:48:50 UTC  CROP  P19 P19_c01.jpg scan_box=555,1099,689,1173 size=700x387 on=G03
2026-12-02 08:48:50 UTC  CROP  P21 P21_c01.jpg scan_box=852,1334,929,1392 size=700x527 on=G04
2026-12-02 08:48:50 UTC  CROP  P22 P22_c01.jpg scan_box=617,1529,1013,1595 size=700x117 on=G05
2026-12-02 08:48:50 UTC  CROP  P23 P23_c01.jpg scan_box=838,1601,1215,1667 size=700x123 on=G05
2026-12-02 08:48:51 UTC  CROP  P25 P25_c01.jpg scan_box=1814,312,1982,370 size=700x242 on=G01
2026-12-02 08:48:51 UTC  CROP  P26 P26_c01.jpg scan_box=2074,312,2302,371 size=700x181 on=G01
2026-12-02 08:48:51 UTC  CROP  P27 P27_c01.jpg scan_box=1995,379,2274,447 size=700x171 on=G01
2026-12-02 08:48:51 UTC  CROP  P29 P29_c01.jpg scan_box=2350,490,2696,579 size=700x180 on=G02
2026-12-02 08:48:51 UTC  CROP  P30 P30_c01.jpg scan_box=2640,573,2888,656 size=700x234 on=G03
2026-12-02 08:48:51 UTC  CROP  P32 P32_c01.jpg scan_box=2581,829,2886,914 size=700x195 on=G03
2026-12-02 08:48:52 UTC  CROP  P34 P34_c01.jpg scan_box=2664,1139,2879,1215 size=700x247
2026-12-02 08:48:52 UTC  CROP  P35 P35_c01.jpg scan_box=2477,1339,2797,1414 size=700x164 on=G04
2026-12-02 08:48:52 UTC  CROP  P38 P38_c01.jpg scan_box=1724,1702,1854,1792 size=700x485
2026-12-02 08:48:52 UTC  CROP  P42 P42_c01.jpg scan_box=2287,2097,2754,2184 size=700x130
2026-12-02 08:48:52 UTC  CROP  P43 P43_c01.jpg scan_box=10,636,337,1005 size=620x700 on=page.jpg
2026-12-02 08:50:25 UTC  CROP  P13 P13_c02.jpg scan_box=306,297,381,354 size=700x532 on=G01
2026-12-02 08:50:26 UTC  CROP  P19 P19_c02.jpg scan_box=693,1092,879,1180 size=700x331 on=G03
2026-12-02 08:51:21 UTC  READINGS  places=28 letters=56 seen_sha256=aef473619c35f518a28f42537c12fd89c4204a8c61e1fb03fd4508fc91e9e119
2026-12-02 08:53:59 UTC  CROP  X01 X01_c01.jpg scan_box=990,1171,1079,1248 size=700x606 on=G04
2026-12-02 08:53:59 UTC  CROP  X02 X02_c01.jpg scan_box=1362,1590,1467,1657 size=700x447 on=G05
2026-12-02 08:53:59 UTC  CROP  X04 X04_c01.jpg scan_box=2369,2006,2497,2088 size=700x448 on=G06
2026-12-02 08:54:00 UTC  CROP  X05 X05_c01.jpg scan_box=2242,2091,2741,2189 size=700x137 on=G06
2026-12-02 08:54:00 UTC  CROP  X06 X06_c01.jpg scan_box=2636,2045,2989,2196 size=700x299 on=page.jpg
2026-12-02 08:55:01 UTC  CROP  X07 X07_c01.jpg scan_box=980,1732,1191,1813 size=700x269 on=G05
2026-12-02 08:57:08 UTC  APPLY  places=28 changed=22 page_sha256=fcc5906a6ef2b6f6ba9389bb36a01abe0178d663b00ee40c5d9500a6db889b16 answers_sha256=5de52aafa2f3448e7d1db6a451b040bdb9dadb6e89635a4c3f2850a82a6be2d2 unknown_commands=1
2026-12-02 08:57:09 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:57:32 UTC  CROP  X08 X08_c01.jpg scan_box=286,849,393,917 size=700x445 on=G03
2026-12-02 08:57:55 UTC  APPLY  places=28 changed=22 page_sha256=44018a557a52dd8e4db14e6d56a32408334e868c71f14745cbda772d80d42c98 answers_sha256=b7f067ab77adb2aa8f0dc3ab0d377a5b20848f8673f6ac3e1ae498eeeac10a26 unknown_commands=0
2026-12-02 08:57:55 UTC  DONE  all conditions hold
2026-12-02 09:17:11 UTC  DONE  all conditions hold
```
