# How the run worked: Q63_03_63_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_03_63_096

Page: cote 63, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 7 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:30 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=38
2026-12-02 08:34:05 UTC  CROP  P03 P03_c01.jpg scan_box=267,758,674,853 size=700x163
2026-12-02 08:34:05 UTC  CROP  P04 P04_c01.jpg scan_box=1109,156,1416,279 size=700x280
2026-12-02 08:34:05 UTC  CROP  P04 P04_c02.jpg scan_box=1117,288,1507,416 size=700x230
2026-12-02 08:34:05 UTC  CROP  P05 P05_c01.jpg scan_box=1053,529,1416,609 size=700x154
2026-12-02 08:34:05 UTC  CROP  P05 P05_c02.jpg scan_box=1094,638,1441,713 size=700x151
2026-12-02 08:34:06 UTC  CROP  P06 P06_c01.jpg scan_box=324,912,564,987 size=700x219 on=G02
2026-12-02 08:34:06 UTC  CROP  P07 P07_c01.jpg scan_box=631,927,781,1010 size=700x387 on=G02
2026-12-02 08:34:06 UTC  CROP  P10 P10_c01.jpg scan_box=721,980,939,1057 size=700x247
2026-12-02 08:34:06 UTC  CROP  P11 P11_c01.jpg scan_box=334,1051,670,1127 size=700x158
2026-12-02 08:34:06 UTC  CROP  P12 P12_c01.jpg scan_box=229,1150,280,1197 size=700x645
2026-12-02 08:34:06 UTC  CROP  P13 P13_c01.jpg scan_box=427,1131,729,1185 size=700x125
2026-12-02 08:34:07 UTC  CROP  P14 P14_c01.jpg scan_box=1050,1100,1290,1182 size=700x239
2026-12-02 08:34:07 UTC  CROP  P16 P16_c01.jpg scan_box=226,1192,446,1257 size=700x207
2026-12-02 08:34:07 UTC  CROP  P18 P18_c01.jpg scan_box=472,1314,581,1371 size=700x366
2026-12-02 08:34:07 UTC  CROP  P21 P21_c01.jpg scan_box=716,1438,1072,1511 size=700x144
2026-12-02 08:34:18 UTC  CROP  P21 P21_c02.jpg scan_box=1070,1423,1351,1525 size=700x254
2026-12-02 08:34:18 UTC  CROP  P23 P23_c01.jpg scan_box=1006,1530,1168,1600 size=700x302
2026-12-02 08:34:18 UTC  CROP  P24 P24_c01.jpg scan_box=249,1613,436,1685 size=700x270
2026-12-02 08:34:19 UTC  CROP  P26 P26_c01.jpg scan_box=836,1625,1013,1714 size=700x352
2026-12-02 08:34:19 UTC  CROP  P28 P28_c01.jpg scan_box=1196,1743,1279,1795 size=700x439
2026-12-02 08:34:19 UTC  CROP  P29 P29_c01.jpg scan_box=118,1817,604,1889 size=700x104
2026-12-02 08:34:19 UTC  CROP  P30 P30_c01.jpg scan_box=314,1855,463,1916 size=700x287
2026-12-02 08:34:20 UTC  CROP  P32 P32_c01.jpg scan_box=572,1866,858,1936 size=700x171
2026-12-02 08:34:20 UTC  CROP  P34 P34_c01.jpg scan_box=482,1921,568,1975 size=700x440
2026-12-02 08:34:20 UTC  CROP  P35 P35_c01.jpg scan_box=579,1916,690,1976 size=700x378
2026-12-02 08:34:20 UTC  CROP  P40 P40_c01.jpg scan_box=558,2020,686,2075 size=700x301
2026-12-02 08:34:20 UTC  CROP  P42 P42_c01.jpg scan_box=251,251,503,449 size=700x550 on=page.jpg
2026-12-02 08:34:21 UTC  CROP  P43 P43_c01.jpg scan_box=498,228,746,422 size=700x548 on=page.jpg
2026-12-02 08:34:21 UTC  CROP  P44 P44_c01.jpg scan_box=346,475,594,723 size=700x700 on=page.jpg
2026-12-02 08:34:21 UTC  CROP  P45 P45_c01.jpg scan_box=582,445,849,677 size=700x608 on=page.jpg
2026-12-02 08:35:38 UTC  READINGS  places=27 letters=51 seen_sha256=00d3827b69551d1dbdc6dc679c9f1ace30c2f9d2ca309fa3a36c33092240865a
2026-12-02 08:42:55 UTC  CROP  P04 P04_c03.jpg scan_box=998,417,1071,489 size=700x690
2026-12-02 08:44:52 UTC  APPLY  places=27 changed=10 page_sha256=123e1cecd8d75f6a7bd5449a66208b00d2c632db29c20be691fc611753e9a68a answers_sha256=aa46dfd45a0838d287a17d368cfe336a155fe4f1b9a0e28653fa5954dae09b01 unknown_commands=0
2026-12-02 08:44:52 UTC  DONE  all conditions hold
2026-12-02 09:03:58 UTC  DONE  all conditions hold
```
