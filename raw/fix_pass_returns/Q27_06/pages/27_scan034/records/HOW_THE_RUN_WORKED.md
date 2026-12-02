# How the run worked: Q27_06_27_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_06_27_034

Page: cote 27, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 13 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:07 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=37
2026-12-02 08:47:57 UTC  CROP  P03 P03_c01.jpg scan_box=1156,180,1498,255 size=700x154
2026-12-02 08:47:57 UTC  CROP  P04 P04_c01.jpg scan_box=302,292,447,342 size=700x241
2026-12-02 08:47:58 UTC  CROP  P05 P05_c01.jpg scan_box=568,384,962,467 size=700x147
2026-12-02 08:47:58 UTC  CROP  P06 P06_c01.jpg scan_box=855,458,975,553 size=700x554
2026-12-02 08:47:58 UTC  CROP  P07 P07_c01.jpg scan_box=307,592,679,679 size=700x164
2026-12-02 08:47:58 UTC  CROP  P08 P08_c01.jpg scan_box=980,573,1117,650 size=700x393
2026-12-02 08:47:58 UTC  CROP  P10 P10_c01.jpg scan_box=651,707,746,771 size=700x472
2026-12-02 08:47:58 UTC  CROP  P12 P12_c01.jpg scan_box=439,840,651,911 size=700x234
2026-12-02 08:47:58 UTC  CROP  P13 P13_c01.jpg scan_box=650,805,754,906 size=700x680
2026-12-02 08:47:59 UTC  CROP  P15 P15_c01.jpg scan_box=860,913,1475,1026 size=700x129
2026-12-02 08:47:59 UTC  CROP  P16 P16_c01.jpg scan_box=928,1032,1671,1129 size=700x91
2026-12-02 08:47:59 UTC  CROP  P18 P18_c01.jpg scan_box=959,1130,1061,1183 size=700x364
2026-12-02 08:47:59 UTC  CROP  P21 P21_c01.jpg scan_box=505,1194,1017,1522 size=700x448
2026-12-02 08:47:59 UTC  CROP  P22 P22_c01.jpg scan_box=1475,1178,1580,1240 size=700x413
2026-12-02 08:47:59 UTC  CROP  P25 P25_c01.jpg scan_box=1283,1331,1504,1418 size=700x276
2026-12-02 08:47:59 UTC  CROP  P26 P26_c01.jpg scan_box=1022,1422,1140,1498 size=700x451
2026-12-02 08:48:00 UTC  CROP  P28 P28_c01.jpg scan_box=1214,1530,1426,1603 size=700x241
2026-12-02 08:48:00 UTC  CROP  P30 P30_c01.jpg scan_box=627,1745,799,1814 size=700x281
2026-12-02 08:48:00 UTC  CROP  P32 P32_c01.jpg scan_box=877,1874,1129,1983 size=700x303
2026-12-02 08:48:00 UTC  CROP  P33 P33_c01.jpg scan_box=398,2003,622,2088 size=700x266
2026-12-02 08:48:00 UTC  CROP  P36 P36_c01.jpg scan_box=405,2078,661,2129 size=700x139
2026-12-02 08:48:00 UTC  CROP  P37 P37_c01.jpg scan_box=1267,2090,1407,2142 size=700x260
2026-12-02 08:48:01 UTC  CROP  P40 P40_c01.jpg scan_box=154,1967,365,2116 size=700x494 on=G05
2026-12-02 08:48:01 UTC  CROP  P41 P41_c01.jpg scan_box=154,1959,396,2120 size=700x466 on=G05
2026-12-02 08:48:55 UTC  CROP  P16 P16_c02.jpg scan_box=925,1028,1137,1132 size=700x343
2026-12-02 08:48:55 UTC  CROP  P36 P36_c02.jpg scan_box=412,2116,667,2152 size=700x99
2026-12-02 08:48:55 UTC  CROP  P40 P40_c02.jpg scan_box=105,1945,407,2122 size=700x410 on=G05
2026-12-02 08:49:43 UTC  READINGS  places=24 letters=46 seen_sha256=32d9ec773b1ca796c2d63f5b1375f500da8246408ee80014f8c63b3eaa56cd6f
2026-12-02 08:53:56 UTC  APPLY  places=24 changed=9 page_sha256=0997025b3cf07bf16e6771221adbfa4d873ff88b2baf85584341bb3abe24b21a answers_sha256=268b9f9ac5ee5ffae1d06cf70f87130aaa471d0a67c910c51d8b85f5e3088dca unknown_commands=0
2026-12-02 08:53:56 UTC  DONE  all conditions hold
2026-12-02 09:24:35 UTC  DONE  all conditions hold
```
