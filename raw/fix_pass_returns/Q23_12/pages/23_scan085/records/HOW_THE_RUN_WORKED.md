# How the run worked: Q23_12_23_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_12_23_085

Page: cote 23, scan 85. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:20:57 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=12
2026-12-02 11:22:41 UTC  CROP  P02 P02_c01.jpg scan_box=1144,466,1281,549 size=700x424
2026-12-02 11:22:41 UTC  CROP  P03 P03_c01.jpg scan_box=1380,625,1620,738 size=700x330
2026-12-02 11:22:41 UTC  CROP  P03 P03_c02.jpg scan_box=868,842,1335,931 size=700x133
2026-12-02 11:22:41 UTC  CROP  P04 P04_c01.jpg scan_box=264,950,636,1039 size=700x167
2026-12-02 11:22:41 UTC  CROP  P05 P05_c01.jpg scan_box=643,1009,1081,1102 size=700x149
2026-12-02 11:22:42 UTC  CROP  P06 P06_c01.jpg scan_box=1064,1080,1639,1161 size=700x99
2026-12-02 11:22:42 UTC  CROP  P07 P07_c01.jpg scan_box=1178,1243,1668,1326 size=700x119
2026-12-02 11:22:42 UTC  CROP  P08 P08_c01.jpg scan_box=677,1339,1059,1431 size=700x169
2026-12-02 11:22:42 UTC  CROP  P09 P09_c01.jpg scan_box=688,1522,1112,1619 size=700x160
2026-12-02 11:22:42 UTC  CROP  P10 P10_c01.jpg scan_box=412,1662,908,1760 size=700x138
2026-12-02 11:22:43 UTC  CROP  P11 P11_c01.jpg scan_box=897,1747,1134,1832 size=700x251
2026-12-02 11:22:43 UTC  CROP  P11 P11_c02.jpg scan_box=943,1833,1229,1917 size=700x206
2026-12-02 11:22:43 UTC  CROP  P12 P12_c01.jpg scan_box=948,1930,1208,2010 size=700x215
2026-12-02 11:22:43 UTC  CROP  P12 P12_c02.jpg scan_box=1012,2013,1280,2108 size=700x248
2026-12-02 11:22:43 UTC  CROP  P13 P13_c01.jpg scan_box=1447,1734,1685,1837 size=700x303 on=G07
2026-12-02 11:24:09 UTC  READINGS  places=12 letters=24 seen_sha256=ccb816f7f0f017bd4e69621781f29494f75ffe005c32ccf99cabfcbdff4ef3d7
2026-12-02 11:25:14 UTC  CROP  P02 P02_c02.jpg scan_box=246,467,601,545 size=700x154
2026-12-02 11:25:15 UTC  CROP  P12 P12_c03.jpg scan_box=1350,2009,1489,2091 size=700x413
2026-12-02 11:27:33 UTC  APPLY  places=12 changed=6 page_sha256=60b04a9a83262d3a622c75ada913b0c48ac41aebab78adac53acd515513add00 answers_sha256=3fe1e4e846c5c7da82b7e3b393d4accff753cec667df002c371bdea2ed4c8143 unknown_commands=0
2026-12-02 11:27:34 UTC  DONE  all conditions hold
2026-12-02 12:07:10 UTC  APPLY  places=12 changed=6 page_sha256=60b04a9a83262d3a622c75ada913b0c48ac41aebab78adac53acd515513add00 answers_sha256=d295c877fce671f14dc04a8fa38340f737e1a5c43ae4ec893b2c6f8d60307cf9 unknown_commands=0
2026-12-02 12:07:10 UTC  DONE  all conditions hold
2026-12-02 12:08:11 UTC  DONE  all conditions hold
```
