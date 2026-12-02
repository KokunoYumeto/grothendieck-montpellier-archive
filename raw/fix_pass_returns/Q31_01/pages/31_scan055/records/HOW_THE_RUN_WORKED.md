# How the run worked: Q31_01_31_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_01_31_055

Page: cote 31, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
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
| INK | 2 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 16 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:56 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=28
2026-12-02 09:05:18 UTC  CROP  P02 P02_c01.jpg scan_box=556,184,774,255 size=700x228
2026-12-02 09:05:18 UTC  CROP  P03 P03_c01.jpg scan_box=993,198,1121,260 size=700x339
2026-12-02 09:05:18 UTC  CROP  P04 P04_c01.jpg scan_box=210,263,362,340 size=700x355
2026-12-02 09:05:19 UTC  CROP  P05 P05_c01.jpg scan_box=197,368,353,445 size=700x346
2026-12-02 09:05:19 UTC  CROP  P06 P06_c01.jpg scan_box=760,361,1028,449 size=700x230
2026-12-02 09:05:19 UTC  CROP  P08 P08_c01.jpg scan_box=768,620,851,682 size=700x523
2026-12-02 09:05:19 UTC  CROP  P09 P09_c01.jpg scan_box=1361,600,1594,701 size=700x303
2026-12-02 09:05:19 UTC  CROP  P10 P10_c01.jpg scan_box=509,689,974,851 size=700x244
2026-12-02 09:05:20 UTC  CROP  P11 P11_c01.jpg scan_box=605,832,896,918 size=700x207
2026-12-02 09:05:20 UTC  CROP  P13 P13_c01.jpg scan_box=1060,916,1351,1010 size=700x226
2026-12-02 09:05:20 UTC  CROP  P15 P15_c01.jpg scan_box=1194,1043,1458,1128 size=700x225
2026-12-02 09:05:20 UTC  CROP  P17 P17_c01.jpg scan_box=603,1104,924,1229 size=700x273
2026-12-02 09:05:20 UTC  CROP  P18 P18_c01.jpg scan_box=274,1248,412,1339 size=700x462
2026-12-02 09:05:20 UTC  CROP  P19 P19_c01.jpg scan_box=828,1336,1129,1425 size=700x207
2026-12-02 09:05:21 UTC  CROP  P20 P20_c01.jpg scan_box=835,1426,1062,1511 size=700x262 on=G04
2026-12-02 09:05:21 UTC  CROP  P21 P21_c01.jpg scan_box=1545,1430,1650,1519 size=700x593
2026-12-02 09:05:21 UTC  CROP  P23 P23_c01.jpg scan_box=1038,1600,1508,1688 size=700x131
2026-12-02 09:05:21 UTC  CROP  P24 P24_c01.jpg scan_box=876,1712,963,1772 size=700x483
2026-12-02 09:05:21 UTC  CROP  P25 P25_c01.jpg scan_box=650,1773,870,1843 size=700x223
2026-12-02 09:05:21 UTC  CROP  P26 P26_c01.jpg scan_box=391,1812,672,1893 size=700x202
2026-12-02 09:05:22 UTC  CROP  P27 P27_c01.jpg scan_box=854,1811,1189,1908 size=700x203
2026-12-02 09:05:22 UTC  CROP  P28 P28_c01.jpg scan_box=810,1972,1160,2068 size=700x192
2026-12-02 09:07:23 UTC  READINGS  places=25 letters=50 seen_sha256=9240f313230b6b8ba34fc3e8fa24fd89b3775496fb433b5abfaf6a5405f06d2e
2026-12-02 09:08:30 UTC  CROP  P09 P09_c02.jpg scan_box=1386,625,1501,695 size=700x426
2026-12-02 09:08:30 UTC  CROP  P28 P28_c02.jpg scan_box=991,1986,1126,2053 size=700x347
2026-12-02 09:10:07 UTC  APPLY  places=25 changed=6 page_sha256=9cf760ef12b8ce7dea18dd9eb9ec9552ef2b739e0a90d0e07c3a24c29cc07cce answers_sha256=6f864b18975ec0e5027bf01145367d8fff19dcac4a6dc74b19501a8b8d07903d unknown_commands=0
2026-12-02 09:10:07 UTC  DONE  all conditions hold
2026-12-02 09:40:54 UTC  DONE  all conditions hold
```
