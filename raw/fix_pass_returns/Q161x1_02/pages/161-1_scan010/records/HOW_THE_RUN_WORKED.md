# How the run worked: Q161x1_02_161-1_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_02_161-1_010

Page: cote 161-1, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 9 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:18 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=29
2026-12-02 08:24:06 UTC  CROP  P01 P01_c01.jpg scan_box=346,47,414,102 size=700x566
2026-12-02 08:24:06 UTC  CROP  P02 P02_c01.jpg scan_box=575,46,865,100 size=700x130
2026-12-02 08:24:06 UTC  CROP  P03 P03_c01.jpg scan_box=686,90,1303,153 size=700x71
2026-12-02 08:24:06 UTC  CROP  P04 P04_c01.jpg scan_box=58,150,264,213 size=700x214
2026-12-02 08:24:07 UTC  CROP  P08 P08_c01.jpg scan_box=1111,238,1222,280 size=700x265
2026-12-02 08:24:07 UTC  CROP  P10 P10_c01.jpg scan_box=315,358,541,416 size=700x180
2026-12-02 08:24:07 UTC  CROP  P10 P10_c02.jpg scan_box=604,346,856,413 size=700x186
2026-12-02 08:24:07 UTC  CROP  P10 P10_c03.jpg scan_box=1029,325,1227,403 size=700x276
2026-12-02 08:24:07 UTC  CROP  P11 P11_c01.jpg scan_box=78,414,138,478 size=656x700
2026-12-02 08:24:07 UTC  CROP  P12 P12_c01.jpg scan_box=444,403,713,468 size=700x169
2026-12-02 08:24:07 UTC  CROP  P13 P13_c01.jpg scan_box=515,458,658,510 size=700x255
2026-12-02 08:24:07 UTC  CROP  P14 P14_c01.jpg scan_box=405,502,591,553 size=700x192
2026-12-02 08:24:08 UTC  CROP  P15 P15_c01.jpg scan_box=1023,536,1176,587 size=700x233
2026-12-02 08:24:08 UTC  CROP  P16 P16_c01.jpg scan_box=87,606,430,715 size=700x222
2026-12-02 08:24:08 UTC  CROP  P17 P17_c01.jpg scan_box=322,679,726,746 size=700x116
2026-12-02 08:24:08 UTC  CROP  P18 P18_c01.jpg scan_box=610,690,793,788 size=700x375
2026-12-02 08:24:08 UTC  CROP  P19 P19_c01.jpg scan_box=930,818,1127,901 size=700x295
2026-12-02 08:24:08 UTC  CROP  P21 P21_c01.jpg scan_box=447,1020,608,1078 size=700x252
2026-12-02 08:24:08 UTC  CROP  P22 P22_c01.jpg scan_box=103,1095,227,1144 size=700x277
2026-12-02 08:24:09 UTC  CROP  P23 P23_c01.jpg scan_box=653,1128,833,1213 size=700x331
2026-12-02 08:24:09 UTC  CROP  P23 P23_c02.jpg scan_box=1014,1130,1279,1232 size=700x269
2026-12-02 08:24:09 UTC  CROP  P26 P26_c01.jpg scan_box=111,1433,321,1516 size=700x277
2026-12-02 08:24:09 UTC  CROP  P28 P28_c01.jpg scan_box=365,1539,1050,1629 size=700x92
2026-12-02 08:24:09 UTC  CROP  P29 P29_c01.jpg scan_box=988,1666,1177,1726 size=700x222
2026-12-02 08:24:49 UTC  CROP  P17 P17_c02.jpg scan_box=878,651,1051,717 size=700x267
2026-12-02 08:24:49 UTC  CROP  P18 P18_c02.jpg scan_box=251,718,606,792 size=700x146
2026-12-02 08:25:34 UTC  READINGS  places=21 letters=41 seen_sha256=182bac63ecb6a5885142da0ca59ad5d0e66c12ea87a3555d88087af911aaf3c1
2026-12-02 08:29:24 UTC  APPLY  places=21 changed=10 page_sha256=2ccf500a450aaa10035c7ead6309829d577633bb116d2200845f680ccdd0f428 answers_sha256=b36dab03ac531ef6543d3873fdffc27547ad7482ebd1926a18866258caa4057e unknown_commands=0
2026-12-02 08:29:24 UTC  DONE  all conditions hold
2026-12-02 09:03:08 UTC  DONE  all conditions hold
```
