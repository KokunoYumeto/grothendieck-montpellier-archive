# How the run worked: Q76_04_76_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_04_76_024

Page: cote 76, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:36 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=46
2026-12-02 11:55:18 UTC  CROP  P04 P04_c01.jpg scan_box=1211,274,1491,328 size=700x135
2026-12-02 11:55:18 UTC  CROP  P05 P05_c01.jpg scan_box=1349,320,1600,404 size=700x234
2026-12-02 11:55:18 UTC  CROP  P06 P06_c01.jpg scan_box=305,390,854,483 size=700x119
2026-12-02 11:55:18 UTC  CROP  P10 P10_c01.jpg scan_box=786,469,1067,544 size=700x187
2026-12-02 11:55:18 UTC  CROP  P11 P11_c01.jpg scan_box=325,526,972,598 size=700x78
2026-12-02 11:55:19 UTC  CROP  P13 P13_c01.jpg scan_box=623,696,870,765 size=700x196
2026-12-02 11:55:19 UTC  CROP  P14 P14_c01.jpg scan_box=974,687,1284,771 size=700x190
2026-12-02 11:55:19 UTC  CROP  P16 P16_c01.jpg scan_box=317,1013,662,1116 size=700x209
2026-12-02 11:55:19 UTC  CROP  P19 P19_c01.jpg scan_box=1350,1103,1635,1197 size=700x231
2026-12-02 11:55:20 UTC  CROP  P20 P20_c01.jpg scan_box=1570,1069,1685,1205 size=592x700
2026-12-02 11:55:20 UTC  CROP  P23 P23_c01.jpg scan_box=78,1399,794,1588 size=700x185
2026-12-02 11:55:20 UTC  CROP  P23 P23_c02.jpg scan_box=110,1707,907,2047 size=700x299 on=G05
2026-12-02 11:55:20 UTC  CROP  P24 P24_c01.jpg scan_box=1065,1319,1378,1402 size=700x186
2026-12-02 11:55:20 UTC  CROP  P27 P27_c01.jpg scan_box=1494,1391,1667,1494 size=700x417 on=G04
2026-12-02 11:55:21 UTC  CROP  P33 P33_c01.jpg scan_box=1073,1817,1173,1886 size=700x483
2026-12-02 11:55:21 UTC  CROP  P41 P41_c01.jpg scan_box=1023,2081,1267,2175 size=700x270
2026-12-02 11:55:21 UTC  CROP  P46 P46_c01.jpg scan_box=977,2262,1226,2327 size=700x183
2026-12-02 11:57:09 UTC  READINGS  places=16 letters=29 seen_sha256=67f023cb1e91690e788f58feea8b18af3258536a90601718e6a4ee8d053e1134
2026-12-02 11:58:33 UTC  CROP  P16 P16_c02.jpg scan_box=495,1022,651,1098 size=700x341
2026-12-02 11:58:33 UTC  CROP  X01 X01_c01.jpg scan_box=1156,983,1556,1073 size=700x158 on=G03
2026-12-02 12:00:31 UTC  CROP  X01 X01_c02.jpg scan_box=1408,982,1552,1067 size=700x413 on=G03
2026-12-02 12:01:47 UTC  APPLY  places=16 changed=6 page_sha256=e320dde1d2cd5f0798e9dc0bad174759de8baedb97feb4f76522afbbc614dbc5 answers_sha256=5472d9454fe1d733bc19f00e71f46ecf069961539d6d2b904d31bf4c6bd28375 unknown_commands=0
2026-12-02 12:01:47 UTC  DONE  all conditions hold
2026-12-02 12:05:26 UTC  APPLY  places=16 changed=6 page_sha256=e320dde1d2cd5f0798e9dc0bad174759de8baedb97feb4f76522afbbc614dbc5 answers_sha256=fd1db759351f2f938bd5301fa58839efe3ea0fb62a9f4922551c45990ea38a11 unknown_commands=0
2026-12-02 12:05:27 UTC  DONE  all conditions hold
2026-12-02 12:11:13 UTC  DONE  all conditions hold
```
