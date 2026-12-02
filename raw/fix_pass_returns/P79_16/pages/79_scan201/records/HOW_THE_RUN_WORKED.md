# How the run worked: P79_16_79_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_16_79_201

Page: cote 79, scan 201. Written by tools/done.py from out/progress.log, 2026-12-02 08:36:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:14:47 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=23
2026-12-02 08:16:16 UTC  CROP  P01 P01_c01.jpg scan_box=795,15,909,68 size=700x325
2026-12-02 08:16:16 UTC  CROP  P03 P03_c01.jpg scan_box=506,151,873,258 size=700x204
2026-12-02 08:16:16 UTC  CROP  P03 P03_c02.jpg scan_box=976,117,1451,197 size=700x118
2026-12-02 08:16:16 UTC  CROP  P03 P03_c03.jpg scan_box=977,187,1428,266 size=700x123
2026-12-02 08:16:16 UTC  CROP  P04 P04_c01.jpg scan_box=1452,185,1663,290 size=700x348
2026-12-02 08:16:17 UTC  CROP  P05 P05_c01.jpg scan_box=493,337,756,405 size=700x181
2026-12-02 08:16:17 UTC  CROP  P06 P06_c01.jpg scan_box=710,549,999,685 size=700x329
2026-12-02 08:16:17 UTC  CROP  P06 P06_c02.jpg scan_box=1091,540,1473,686 size=700x268
2026-12-02 08:16:17 UTC  CROP  P06 P06_c03.jpg scan_box=988,737,1507,819 size=700x111
2026-12-02 08:16:17 UTC  CROP  P08 P08_c01.jpg scan_box=1032,946,1170,1011 size=700x330
2026-12-02 08:16:17 UTC  CROP  P09 P09_c01.jpg scan_box=1231,949,1394,1021 size=700x309
2026-12-02 08:16:17 UTC  CROP  P10 P10_c01.jpg scan_box=1311,940,1605,1010 size=700x167
2026-12-02 08:16:18 UTC  CROP  P11 P11_c01.jpg scan_box=804,1008,1114,1091 size=700x187
2026-12-02 08:16:18 UTC  CROP  P11 P11_c02.jpg scan_box=1237,994,1527,1077 size=700x200
2026-12-02 08:16:18 UTC  CROP  P12 P12_c01.jpg scan_box=687,1081,1121,1155 size=700x119
2026-12-02 08:16:18 UTC  CROP  P14 P14_c01.jpg scan_box=1346,1066,1603,1135 size=700x188
2026-12-02 08:16:18 UTC  CROP  P17 P17_c01.jpg scan_box=347,1343,765,1404 size=700x102
2026-12-02 08:16:18 UTC  CROP  P18 P18_c01.jpg scan_box=907,1583,1040,1665 size=700x432
2026-12-02 08:16:18 UTC  CROP  P18 P18_c02.jpg scan_box=1136,1559,1644,1671 size=700x154
2026-12-02 08:16:19 UTC  CROP  P18 P18_c03.jpg scan_box=1113,1696,1648,1805 size=700x143
2026-12-02 08:16:19 UTC  CROP  P18 P18_c04.jpg scan_box=1130,1795,1665,1912 size=700x153
2026-12-02 08:16:19 UTC  CROP  P19 P19_c01.jpg scan_box=1416,1965,1573,2026 size=700x272
2026-12-02 08:16:19 UTC  CROP  P20 P20_c01.jpg scan_box=486,2071,810,2166 size=700x205
2026-12-02 08:16:19 UTC  CROP  P20 P20_c02.jpg scan_box=1029,2027,1468,2160 size=700x212
2026-12-02 08:16:19 UTC  CROP  P22 P22_c01.jpg scan_box=185,2227,807,2321 size=700x106
2026-12-02 08:16:19 UTC  CROP  P23 P23_c01.jpg scan_box=556,2271,786,2339 size=700x207
2026-12-02 08:16:20 UTC  CROP  P23 P23_c02.jpg scan_box=832,2271,1043,2339 size=700x226
2026-12-02 08:16:20 UTC  CROP  P24 P24_c01.jpg scan_box=30,515,533,819 size=700x423
2026-12-02 08:16:20 UTC  CROP  P24 P24_c02.jpg scan_box=18,755,372,1059 size=700x601
2026-12-02 08:16:20 UTC  CROP  P25 P25_c01.jpg scan_box=359,880,739,1092 size=700x391
2026-12-02 08:16:20 UTC  CROP  P26 P26_c01.jpg scan_box=18,2011,292,2222 size=700x539 on=G05
2026-12-02 08:16:20 UTC  CROP  P27 P27_c01.jpg scan_box=1130,2227,1660,2340 size=700x149 on=G05
2026-12-02 08:16:40 UTC  CROP  P26 P26_c02.jpg scan_box=15,2080,343,2279 size=700x425 on=G05
2026-12-02 08:18:01 UTC  READINGS  places=22 letters=44 seen_sha256=17da7455dac31c575b1dcc5d17f4821152da5b7d35543f74486bb648ca747c18
2026-12-02 08:27:22 UTC  APPLY  places=22 changed=9 page_sha256=6b7047cffe037d0931cedfaec0b165ee045672675903f5d2a799803b7d96378e answers_sha256=98e537df9f7666248fb078374259b8517e646c7b2cd76033e214a20c08204866 unknown_commands=0
2026-12-02 08:27:22 UTC  DONE  all conditions hold
2026-12-02 08:34:59 UTC  APPLY  places=22 changed=10 page_sha256=d497f791bec8258fdcacbf0aa5081b66636cb3cbcc4f2eb57b4f773924809c2e answers_sha256=98e537df9f7666248fb078374259b8517e646c7b2cd76033e214a20c08204866 unknown_commands=0
2026-12-02 08:34:59 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:35:35 UTC  APPLY  places=22 changed=9 page_sha256=6b7047cffe037d0931cedfaec0b165ee045672675903f5d2a799803b7d96378e answers_sha256=98e537df9f7666248fb078374259b8517e646c7b2cd76033e214a20c08204866 unknown_commands=0
2026-12-02 08:35:35 UTC  DONE  all conditions hold
2026-12-02 08:36:16 UTC  DONE  all conditions hold
```
