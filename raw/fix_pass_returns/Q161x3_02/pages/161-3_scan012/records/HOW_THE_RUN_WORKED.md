# How the run worked: Q161x3_02_161-3_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_02_161-3_012

Page: cote 161-3, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:45 UTC.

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
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:28 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=25
2026-12-02 08:46:24 UTC  CROP  P02 P02_c01.jpg scan_box=373,235,618,319 size=700x240
2026-12-02 08:46:24 UTC  CROP  P05 P05_c01.jpg scan_box=587,441,755,520 size=700x329
2026-12-02 08:46:24 UTC  CROP  P06 P06_c01.jpg scan_box=1288,500,1513,589 size=700x277
2026-12-02 08:46:24 UTC  CROP  P07 P07_c01.jpg scan_box=401,723,690,771 size=700x116
2026-12-02 08:46:24 UTC  CROP  P08 P08_c01.jpg scan_box=684,779,850,872 size=700x392
2026-12-02 08:46:25 UTC  CROP  P08 P08_c02.jpg scan_box=985,778,1148,880 size=700x438
2026-12-02 08:46:25 UTC  CROP  P09 P09_c01.jpg scan_box=733,946,964,996 size=700x152
2026-12-02 08:46:25 UTC  CROP  P09 P09_c02.jpg scan_box=848,1000,1037,1071 size=700x263
2026-12-02 08:46:25 UTC  CROP  P09 P09_c03.jpg scan_box=878,1051,1037,1136 size=700x374
2026-12-02 08:46:25 UTC  CROP  P09 P09_c04.jpg scan_box=1375,1133,1635,1194 size=700x164
2026-12-02 08:46:25 UTC  CROP  P10 P10_c01.jpg scan_box=288,1338,547,1420 size=700x222
2026-12-02 08:46:26 UTC  CROP  P11 P11_c01.jpg scan_box=646,1338,732,1400 size=700x505
2026-12-02 08:46:26 UTC  CROP  P12 P12_c01.jpg scan_box=1310,1341,1410,1392 size=700x357
2026-12-02 08:46:26 UTC  CROP  P13 P13_c01.jpg scan_box=257,1409,400,1517 size=700x529
2026-12-02 08:46:26 UTC  CROP  P13 P13_c02.jpg scan_box=661,1415,789,1519 size=700x569
2026-12-02 08:46:27 UTC  CROP  P13 P13_c03.jpg scan_box=1282,1413,1483,1571 size=700x550
2026-12-02 08:46:27 UTC  CROP  P13 P13_c04.jpg scan_box=540,1518,889,1695 size=700x355
2026-12-02 08:46:27 UTC  CROP  P15 P15_c01.jpg scan_box=1139,1649,1340,1769 size=700x418
2026-12-02 08:46:27 UTC  CROP  P16 P16_c01.jpg scan_box=499,1777,608,1838 size=700x392
2026-12-02 08:46:27 UTC  CROP  P17 P17_c01.jpg scan_box=1196,1768,1468,1859 size=700x234
2026-12-02 08:46:27 UTC  CROP  P18 P18_c01.jpg scan_box=1511,1766,1588,1829 size=700x573
2026-12-02 08:46:28 UTC  CROP  P19 P19_c01.jpg scan_box=287,1865,412,1935 size=700x392
2026-12-02 08:46:28 UTC  CROP  P20 P20_c01.jpg scan_box=788,1808,1079,1931 size=700x296
2026-12-02 08:46:28 UTC  CROP  P21 P21_c01.jpg scan_box=1227,1856,1371,1916 size=700x292
2026-12-02 08:46:28 UTC  CROP  P23 P23_c01.jpg scan_box=1324,1993,1428,2052 size=700x397
2026-12-02 08:46:28 UTC  CROP  P24 P24_c01.jpg scan_box=995,2141,1064,2195 size=700x548
2026-12-02 08:48:29 UTC  READINGS  places=21 letters=42 seen_sha256=a88feab1851836c98252172b41494e11b234d335414b3f23e45c06b17c1c4489
2026-12-02 08:52:37 UTC  APPLY  places=21 changed=9 page_sha256=c73be0c2858dab525d7f5bf12b2afe27e2ae5e855bf49a2638445e22734df435 answers_sha256=126da1f1a9007593f9be8f4a4b0bc25b9d0ac83f0e43d21b406d8f63e7552a79 unknown_commands=0
2026-12-02 08:52:37 UTC  DONE  all conditions hold
2026-12-02 09:03:31 UTC  APPLY  places=21 changed=9 page_sha256=c73be0c2858dab525d7f5bf12b2afe27e2ae5e855bf49a2638445e22734df435 answers_sha256=9927a6995b03b2c1f7ed9a7032ee9b22bef671e963acd2d21a12863019184fa5 unknown_commands=0
2026-12-02 09:03:31 UTC  DONE  all conditions hold
2026-12-02 09:05:45 UTC  DONE  all conditions hold
```
