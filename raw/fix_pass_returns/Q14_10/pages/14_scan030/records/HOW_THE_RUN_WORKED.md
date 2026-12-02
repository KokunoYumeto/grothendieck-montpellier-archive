# How the run worked: Q14_10_14_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_10_14_030

Page: cote 14, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 10:15:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:47:51 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 09:49:34 UTC  CROP  P01 P01_c01.jpg scan_box=245,160,326,244 size=675x700
2026-12-02 09:49:34 UTC  CROP  P02 P02_c01.jpg scan_box=254,252,451,353 size=700x359
2026-12-02 09:49:35 UTC  CROP  P03 P03_c01.jpg scan_box=825,247,1056,336 size=700x270
2026-12-02 09:49:35 UTC  CROP  P04 P04_c01.jpg scan_box=376,352,754,459 size=700x198
2026-12-02 09:49:35 UTC  CROP  P04 P04_c02.jpg scan_box=772,364,1055,471 size=700x265
2026-12-02 09:49:35 UTC  CROP  P05 P05_c01.jpg scan_box=1344,376,1656,493 size=700x262
2026-12-02 09:49:35 UTC  CROP  P06 P06_c01.jpg scan_box=278,474,659,567 size=700x171
2026-12-02 09:49:35 UTC  CROP  P07 P07_c01.jpg scan_box=536,630,626,703 size=700x568
2026-12-02 09:49:36 UTC  CROP  P10 P10_c01.jpg scan_box=417,840,861,956 size=700x183
2026-12-02 09:49:36 UTC  CROP  P12 P12_c01.jpg scan_box=248,958,874,1045 size=700x97
2026-12-02 09:49:36 UTC  CROP  P13 P13_c01.jpg scan_box=338,1009,856,1089 size=700x108
2026-12-02 09:49:36 UTC  CROP  P14 P14_c01.jpg scan_box=933,1054,1651,1161 size=700x104
2026-12-02 09:49:36 UTC  CROP  P16 P16_c01.jpg scan_box=1070,1196,1472,1314 size=700x205
2026-12-02 09:49:36 UTC  CROP  P17 P17_c01.jpg scan_box=284,1342,692,1436 size=700x161
2026-12-02 09:49:36 UTC  CROP  P21 P21_c01.jpg scan_box=511,1545,1006,1612 size=700x95
2026-12-02 09:49:37 UTC  CROP  P21 P21_c02.jpg scan_box=930,1611,1379,1696 size=700x133
2026-12-02 09:49:37 UTC  CROP  P22 P22_c01.jpg scan_box=628,1706,828,1813 size=700x374
2026-12-02 09:49:37 UTC  CROP  P22 P22_c02.jpg scan_box=886,1712,1248,1820 size=700x209
2026-12-02 09:49:37 UTC  CROP  P23 P23_c01.jpg scan_box=1232,1809,1483,1906 size=700x271
2026-12-02 09:49:37 UTC  CROP  P24 P24_c01.jpg scan_box=0,692,379,1033 size=700x630 on=page.jpg
2026-12-02 09:49:37 UTC  CROP  P25 P25_c01.jpg scan_box=0,963,287,1182 size=700x534 on=page.jpg
2026-12-02 09:49:37 UTC  CROP  P26 P26_c01.jpg scan_box=0,1571,280,1889 size=616x700 on=page.jpg
2026-12-02 09:50:58 UTC  CROP  P14 P14_c02.jpg scan_box=1356,1057,1645,1155 size=700x237
2026-12-02 09:50:58 UTC  CROP  P04 P04_c03.jpg scan_box=378,388,434,446 size=676x700
2026-12-02 09:52:07 UTC  READINGS  places=20 letters=39 seen_sha256=3af27294dc55d8bb37a01fe795448b647b7a3a312ca9d50a2b18cf2470fe69a9
2026-12-02 09:55:11 UTC  APPLY  places=20 changed=15 page_sha256=24c8d12ecd6b6d6be37d1798b6bbb4d3479f94150fc0fffdac575fbd177bbb08 answers_sha256=8d11fc80e49b5f8a9ac84d137652074a18ca4af8f35d641d24e8811aefe56835 unknown_commands=0
2026-12-02 09:55:11 UTC  DONE  all conditions hold
2026-12-02 10:13:56 UTC  APPLY  places=20 changed=15 page_sha256=24c8d12ecd6b6d6be37d1798b6bbb4d3479f94150fc0fffdac575fbd177bbb08 answers_sha256=b540853ec7c0a4e2bd20b2637c37ef4dcc19763c1522ccf171fc3b1ec438732f unknown_commands=0
2026-12-02 10:13:56 UTC  DONE  all conditions hold
2026-12-02 10:15:23 UTC  DONE  all conditions hold
```
