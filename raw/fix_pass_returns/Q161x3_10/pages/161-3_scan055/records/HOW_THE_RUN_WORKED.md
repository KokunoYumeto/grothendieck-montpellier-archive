# How the run worked: Q161x3_10_161-3_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_10_161-3_055

Page: cote 161-3, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 08:41:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:42 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=35
2026-12-02 08:19:53 UTC  CROP  P01 P01_c01.jpg scan_box=465,55,550,111 size=700x461
2026-12-02 08:19:53 UTC  CROP  P02 P02_c01.jpg scan_box=577,52,734,113 size=700x272
2026-12-02 08:19:53 UTC  CROP  P05 P05_c01.jpg scan_box=389,196,496,275 size=700x517
2026-12-02 08:19:53 UTC  CROP  P06 P06_c01.jpg scan_box=1407,195,1502,273 size=700x575
2026-12-02 08:19:53 UTC  CROP  P07 P07_c01.jpg scan_box=517,263,776,335 size=700x195
2026-12-02 08:19:54 UTC  CROP  P08 P08_c01.jpg scan_box=830,264,1008,353 size=700x350
2026-12-02 08:19:54 UTC  CROP  P10 P10_c01.jpg scan_box=228,363,409,431 size=700x263
2026-12-02 08:19:54 UTC  CROP  P11 P11_c01.jpg scan_box=827,563,1038,631 size=700x226
2026-12-02 08:19:54 UTC  CROP  P13 P13_c01.jpg scan_box=1521,630,1687,681 size=700x215
2026-12-02 08:19:54 UTC  CROP  P14 P14_c01.jpg scan_box=446,799,607,919 size=700x522
2026-12-02 08:19:54 UTC  CROP  P16 P16_c01.jpg scan_box=983,883,1151,948 size=700x271
2026-12-02 08:19:55 UTC  CROP  P18 P18_c01.jpg scan_box=435,1330,707,1395 size=700x167
2026-12-02 08:19:55 UTC  CROP  P19 P19_c01.jpg scan_box=469,1446,695,1521 size=700x232
2026-12-02 08:19:55 UTC  CROP  P21 P21_c01.jpg scan_box=1206,1499,1404,1589 size=700x318
2026-12-02 08:19:55 UTC  CROP  P22 P22_c01.jpg scan_box=884,1595,1087,1684 size=700x307
2026-12-02 08:19:55 UTC  CROP  P22 P22_c02.jpg scan_box=1174,1595,1464,1684 size=700x215
2026-12-02 08:19:55 UTC  CROP  P23 P23_c01.jpg scan_box=441,1701,847,1857 size=700x269
2026-12-02 08:19:56 UTC  CROP  P24 P24_c01.jpg scan_box=723,1874,1032,1967 size=700x211
2026-12-02 08:19:56 UTC  CROP  P25 P25_c01.jpg scan_box=809,1839,968,1890 size=700x225
2026-12-02 08:19:56 UTC  CROP  P26 P26_c01.jpg scan_box=1207,1868,1556,1970 size=700x205
2026-12-02 08:19:56 UTC  CROP  P28 P28_c01.jpg scan_box=984,1963,1416,2041 size=700x126
2026-12-02 08:19:56 UTC  CROP  P29 P29_c01.jpg scan_box=662,1994,1086,2043 size=700x81
2026-12-02 08:19:56 UTC  CROP  P29 P29_c02.jpg scan_box=1069,1986,1503,2043 size=700x92
2026-12-02 08:19:57 UTC  CROP  P31 P31_c01.jpg scan_box=236,2032,364,2082 size=700x273
2026-12-02 08:19:57 UTC  CROP  P33 P33_c01.jpg scan_box=552,2132,674,2184 size=700x298
2026-12-02 08:19:57 UTC  CROP  P34 P34_c01.jpg scan_box=690,2131,822,2190 size=700x313
2026-12-02 08:19:57 UTC  CROP  P35 P35_c01.jpg scan_box=1150,2144,1544,2216 size=700x128
2026-12-02 08:19:57 UTC  CROP  P36 P36_c01.jpg scan_box=1316,659,1696,959 size=700x553 on=G02
2026-12-02 08:19:57 UTC  CROP  P37 P37_c01.jpg scan_box=7,856,287,1210 size=554x700 on=page.jpg
2026-12-02 08:19:58 UTC  CROP  P37 P37_c02.jpg scan_box=7,1186,298,1481 size=691x700 on=page.jpg
2026-12-02 08:24:36 UTC  READINGS  places=27 letters=53 seen_sha256=bd65a2fa1fd761dc8cfcff16c97170bc29b07407d0f02313c8d2739776d0347a
2026-12-02 08:29:53 UTC  CROP  P22 P22_c03.jpg scan_box=1024,1597,1217,1661 size=700x232
2026-12-02 08:29:53 UTC  CROP  P10 P10_c02.jpg scan_box=549,352,961,442 size=700x153
2026-12-02 08:29:54 UTC  CROP  X01 X01_c01.jpg scan_box=206,1249,328,1350 size=700x580 on=G03
2026-12-02 08:32:26 UTC  CROP  P36 P36_c02.jpg scan_box=1544,674,1703,767 size=700x409 on=G02
2026-12-02 08:39:59 UTC  APPLY  places=27 changed=12 page_sha256=58909ffa20d2801f6fc79d3de578ccae45d8e866c14588653cc744d468e4cbe2 answers_sha256=15acafbb2d741f147fc563a4147bb1b45adc5e4da16dee3362b76cfd23d8aefc unknown_commands=0
2026-12-02 08:39:59 UTC  DONE  all conditions hold
2026-12-02 08:41:34 UTC  DONE  all conditions hold
```
