# How the run worked: P79_28_79_260

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_28_79_260

Page: cote 79, scan 260. Written by tools/done.py from out/progress.log, 2026-12-02 08:36:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:30 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=28
2026-12-02 08:13:21 UTC  CROP  P02 P02_c01.jpg scan_box=294,302,821,443 size=700x187
2026-12-02 08:13:21 UTC  CROP  P02 P02_c02.jpg scan_box=772,304,1154,501 size=700x361
2026-12-02 08:13:22 UTC  CROP  P02 P02_c03.jpg scan_box=417,521,781,588 size=700x129
2026-12-02 08:13:22 UTC  CROP  P03 P03_c01.jpg scan_box=345,578,872,692 size=700x151
2026-12-02 08:13:22 UTC  CROP  P05 P05_c01.jpg scan_box=293,773,723,860 size=700x142
2026-12-02 08:13:22 UTC  CROP  P07 P07_c01.jpg scan_box=296,860,431,960 size=700x519
2026-12-02 08:13:22 UTC  CROP  P08 P08_c01.jpg scan_box=634,869,1026,985 size=700x207
2026-12-02 08:13:22 UTC  CROP  P09 P09_c01.jpg scan_box=747,948,1129,1093 size=700x266
2026-12-02 08:13:22 UTC  CROP  P10 P10_c01.jpg scan_box=1320,958,1571,1064 size=700x296
2026-12-02 08:13:23 UTC  CROP  P11 P11_c01.jpg scan_box=301,1110,427,1205 size=700x528
2026-12-02 08:13:23 UTC  CROP  P12 P12_c01.jpg scan_box=402,1063,965,1183 size=700x149
2026-12-02 08:13:23 UTC  CROP  P13 P13_c01.jpg scan_box=1206,1042,1505,1151 size=700x255
2026-12-02 08:13:23 UTC  CROP  P14 P14_c01.jpg scan_box=631,1243,1033,1352 size=700x190
2026-12-02 08:13:23 UTC  CROP  P15 P15_c01.jpg scan_box=312,1377,546,1467 size=700x269
2026-12-02 08:13:23 UTC  CROP  P17 P17_c01.jpg scan_box=800,1485,1163,1603 size=700x228
2026-12-02 08:13:23 UTC  CROP  P18 P18_c01.jpg scan_box=316,1616,460,1701 size=700x413
2026-12-02 08:13:24 UTC  CROP  P19 P19_c01.jpg scan_box=595,1592,926,1679 size=700x184
2026-12-02 08:13:24 UTC  CROP  P20 P20_c01.jpg scan_box=1190,1547,1520,1630 size=700x176
2026-12-02 08:13:24 UTC  CROP  P21 P21_c01.jpg scan_box=613,1671,928,1799 size=700x284
2026-12-02 08:13:24 UTC  CROP  P21 P21_c02.jpg scan_box=916,1653,1266,1820 size=700x334
2026-12-02 08:13:24 UTC  CROP  P22 P22_c01.jpg scan_box=547,1959,1141,2070 size=700x131
2026-12-02 08:13:24 UTC  CROP  P22 P22_c02.jpg scan_box=1320,1921,1573,2021 size=700x277
2026-12-02 08:13:24 UTC  CROP  P23 P23_c01.jpg scan_box=480,2101,614,2168 size=700x350
2026-12-02 08:13:25 UTC  CROP  P24 P24_c01.jpg scan_box=771,2064,992,2165 size=700x320
2026-12-02 08:13:25 UTC  CROP  P25 P25_c01.jpg scan_box=644,2214,815,2314 size=700x409
2026-12-02 08:13:25 UTC  CROP  P26 P26_c01.jpg scan_box=1005,2195,1105,2263 size=700x476
2026-12-02 08:13:25 UTC  CROP  P28 P28_c01.jpg scan_box=558,2249,1221,2338 size=700x94
2026-12-02 08:13:25 UTC  CROP  P28 P28_c02.jpg scan_box=1292,2237,1624,2340 size=700x217
2026-12-02 08:13:25 UTC  CROP  P29 P29_c01.jpg scan_box=1380,262,1638,446 size=700x499 on=G02
2026-12-02 08:13:25 UTC  CROP  P29 P29_c02.jpg scan_box=1385,392,1660,572 size=700x458 on=G02
2026-12-02 08:15:42 UTC  READINGS  places=24 letters=48 seen_sha256=09cbc62fa10cfa5be62b6efc71a0ee9bae87bc50bfdadb4142c917ab12eb5721
2026-12-02 08:17:35 UTC  CROP  P02 P02_c04.jpg scan_box=550,321,640,386 size=700x506
2026-12-02 08:17:35 UTC  CROP  P08 P08_c02.jpg scan_box=917,862,1020,956 size=700x639
2026-12-02 08:19:34 UTC  APPLY  places=24 changed=7 page_sha256=24d497e28d51fa8392d43891cfbc38747ece2ee5580828133a2a33bebfe69e8c answers_sha256=e24011169a82ec709910043b5e078a1e0d06dc6e347e314fa70cef50132fecd6 unknown_commands=0
2026-12-02 08:19:34 UTC  DONE  all conditions hold
2026-12-02 08:36:59 UTC  DONE  all conditions hold
```
