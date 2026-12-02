# How the run worked: Q85_10_85_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_10_85_052

Page: cote 85, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:09 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=35
2026-12-02 11:39:36 UTC  CROP  P01 P01_c01.jpg scan_box=338,48,507,130 size=700x340
2026-12-02 11:39:37 UTC  CROP  P02 P02_c01.jpg scan_box=835,44,948,130 size=700x533
2026-12-02 11:39:37 UTC  CROP  P03 P03_c01.jpg scan_box=990,50,1066,123 size=700x672
2026-12-02 11:39:37 UTC  CROP  P07 P07_c01.jpg scan_box=1138,235,1210,310 size=672x700
2026-12-02 11:39:37 UTC  CROP  P08 P08_c01.jpg scan_box=289,291,344,364 size=527x700
2026-12-02 11:39:37 UTC  CROP  P09 P09_c01.jpg scan_box=353,293,657,385 size=700x212
2026-12-02 11:39:38 UTC  CROP  P12 P12_c01.jpg scan_box=295,471,352,536 size=614x700
2026-12-02 11:39:38 UTC  CROP  P13 P13_c01.jpg scan_box=424,569,665,683 size=700x331
2026-12-02 11:39:38 UTC  CROP  P14 P14_c01.jpg scan_box=948,493,1056,577 size=700x544
2026-12-02 11:39:38 UTC  CROP  P15 P15_c01.jpg scan_box=1106,501,1181,569 size=700x635
2026-12-02 11:39:39 UTC  CROP  P17 P17_c01.jpg scan_box=561,702,726,807 size=700x445
2026-12-02 11:39:39 UTC  CROP  P18 P18_c01.jpg scan_box=778,648,940,722 size=700x320
2026-12-02 11:39:39 UTC  CROP  P19 P19_c01.jpg scan_box=909,704,980,776 size=690x700
2026-12-02 11:39:39 UTC  CROP  P20 P20_c01.jpg scan_box=1424,680,1527,778 size=700x666
2026-12-02 11:39:39 UTC  CROP  P21 P21_c01.jpg scan_box=589,822,714,927 size=700x588
2026-12-02 11:39:40 UTC  CROP  P22 P22_c01.jpg scan_box=785,786,954,856 size=700x290
2026-12-02 11:39:40 UTC  CROP  P23 P23_c01.jpg scan_box=815,834,992,919 size=700x336
2026-12-02 11:39:40 UTC  CROP  P24 P24_c01.jpg scan_box=1091,1119,1324,1201 size=700x246
2026-12-02 11:39:40 UTC  CROP  P25 P25_c01.jpg scan_box=343,1390,433,1472 size=700x638
2026-12-02 11:39:40 UTC  CROP  P28 P28_c01.jpg scan_box=345,1674,600,1768 size=700x258
2026-12-02 11:39:41 UTC  CROP  P30 P30_c01.jpg scan_box=1005,1673,1138,1757 size=700x442
2026-12-02 11:39:41 UTC  CROP  P31 P31_c01.jpg scan_box=341,1769,443,1843 size=700x508
2026-12-02 11:39:41 UTC  CROP  P33 P33_c01.jpg scan_box=1042,2063,1268,2143 size=700x248
2026-12-02 11:39:41 UTC  CROP  P35 P35_c01.jpg scan_box=781,2226,1082,2289 size=700x147
2026-12-02 11:39:41 UTC  CROP  P35 P35_c02.jpg scan_box=916,2277,1283,2344 size=700x128
2026-12-02 11:39:41 UTC  CROP  P41 P41_c01.jpg scan_box=36,2240,136,2352 size=625x700
2026-12-02 11:41:59 UTC  READINGS  places=25 letters=47 seen_sha256=2430e262ee1de1aea9d0e87725d85a4a4c63cff8c5a7a16963e89e73490d314e
2026-12-02 11:45:10 UTC  APPLY  places=25 changed=10 page_sha256=39973d3faaa52062ed590ad5764dbcfc391033ed87169adc2955141ce5093fed answers_sha256=f3b79ccfa35fb362e18a072b5d26bbaa846e6872887c51f9dd6c53c2bde99d6f unknown_commands=0
2026-12-02 11:45:10 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
