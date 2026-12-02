# How the run worked: Q100_05_100_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_05_100_027

Page: cote 100, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 20:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:43:41 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 19:45:02 UTC  CROP  P01 P01_c01.jpg scan_box=1063,18,1517,91 size=700x113
2026-12-02 19:45:03 UTC  CROP  P05 P05_c01.jpg scan_box=1366,211,1488,268 size=700x327
2026-12-02 19:45:03 UTC  CROP  P06 P06_c01.jpg scan_box=849,323,1053,397 size=700x254
2026-12-02 19:45:03 UTC  CROP  P08 P08_c01.jpg scan_box=405,410,936,465 size=700x73
2026-12-02 19:45:04 UTC  CROP  P09 P09_c01.jpg scan_box=1187,431,1665,485 size=700x79
2026-12-02 19:45:04 UTC  CROP  P10 P10_c01.jpg scan_box=1016,507,1237,573 size=700x209
2026-12-02 19:45:04 UTC  CROP  P11 P11_c01.jpg scan_box=842,655,1013,713 size=700x237
2026-12-02 19:45:05 UTC  CROP  P12 P12_c01.jpg scan_box=1096,617,1322,698 size=700x251
2026-12-02 19:45:05 UTC  CROP  P13 P13_c01.jpg scan_box=849,834,1226,895 size=700x113
2026-12-02 19:45:05 UTC  CROP  P15 P15_c01.jpg scan_box=732,970,902,1044 size=700x305
2026-12-02 19:45:06 UTC  CROP  P16 P16_c01.jpg scan_box=1064,955,1278,1017 size=700x203
2026-12-02 19:45:06 UTC  CROP  P17 P17_c01.jpg scan_box=151,636,511,849 size=700x414 on=G02
2026-12-02 19:45:06 UTC  CROP  P17 P17_c02.jpg scan_box=144,712,526,915 size=700x372 on=G03
2026-12-02 19:45:06 UTC  CROP  P18 P18_c01.jpg scan_box=266,1087,836,1163 size=700x93
2026-12-02 19:45:07 UTC  CROP  P19 P19_c01.jpg scan_box=915,1071,1148,1155 size=700x252
2026-12-02 19:45:07 UTC  CROP  P19 P19_c02.jpg scan_box=1147,1072,1418,1151 size=700x204
2026-12-02 19:45:08 UTC  CROP  P21 P21_c01.jpg scan_box=274,1276,466,1336 size=700x219
2026-12-02 19:45:08 UTC  CROP  P22 P22_c01.jpg scan_box=568,1242,885,1323 size=700x179
2026-12-02 19:45:08 UTC  CROP  P22 P22_c02.jpg scan_box=1016,1227,1305,1310 size=700x201
2026-12-02 19:45:09 UTC  CROP  P23 P23_c01.jpg scan_box=919,1575,1242,1674 size=700x215
2026-12-02 19:45:09 UTC  CROP  P24 P24_c01.jpg scan_box=32,1097,334,1339 size=700x561 on=G04
2026-12-02 19:45:09 UTC  CROP  P25 P25_c01.jpg scan_box=16,1567,307,1768 size=700x484 on=G05
2026-12-02 19:46:38 UTC  READINGS  places=20 letters=38 seen_sha256=eadfa07d983283d4f027c035399200b7a419e7429d8b4c6f65474aefca4be97e
2026-12-02 19:48:41 UTC  CROP  P09 P09_c02.jpg scan_box=1195,441,1344,482 size=700x193
2026-12-02 19:48:42 UTC  CROP  P26 P26_c01.jpg scan_box=30,1140,310,1324 size=700x460 on=G04
2026-12-02 19:48:42 UTC  CROP  P19 P19_c03.jpg scan_box=938,1081,1139,1150 size=700x240
2026-12-02 19:51:14 UTC  APPLY-STOPPED  rows P23 and P25 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:51:38 UTC  APPLY  places=20 changed=11 page_sha256=19240800a1f638b78b6d6497b3b99b929a442c9bbe78f6fb822cac12166a4001 answers_sha256=31f2e1d1ba1e16a41e050093ff1f60a5e9367d73edf724a49c19aa907cab0b8d unknown_commands=0
2026-12-02 19:51:38 UTC  DONE  all conditions hold
2026-12-02 20:08:34 UTC  DONE  all conditions hold
```
