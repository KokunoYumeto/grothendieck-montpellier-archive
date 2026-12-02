# How the run worked: Q18_07_18_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_07_18_036

Page: cote 18, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:57 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=23
2026-12-02 08:32:08 UTC  CROP  P03 P03_c01.jpg scan_box=574,139,770,232 size=700x332
2026-12-02 08:32:08 UTC  CROP  P04 P04_c01.jpg scan_box=397,232,480,319 size=668x700
2026-12-02 08:32:09 UTC  CROP  P05 P05_c01.jpg scan_box=515,310,680,410 size=700x424
2026-12-02 08:32:09 UTC  CROP  P06 P06_c01.jpg scan_box=872,411,1154,498 size=700x216
2026-12-02 08:32:09 UTC  CROP  P06 P06_c02.jpg scan_box=893,574,1175,663 size=700x221
2026-12-02 08:32:09 UTC  CROP  P07 P07_c01.jpg scan_box=711,722,1052,849 size=700x261
2026-12-02 08:32:09 UTC  CROP  P08 P08_c01.jpg scan_box=1040,838,1144,910 size=700x485
2026-12-02 08:32:09 UTC  CROP  P09 P09_c01.jpg scan_box=657,935,865,1040 size=700x353
2026-12-02 08:32:10 UTC  CROP  P10 P10_c01.jpg scan_box=336,1102,495,1175 size=700x321
2026-12-02 08:32:10 UTC  CROP  P11 P11_c01.jpg scan_box=698,1080,841,1145 size=700x318
2026-12-02 08:32:10 UTC  CROP  P12 P12_c01.jpg scan_box=443,1160,886,1245 size=700x134
2026-12-02 08:32:10 UTC  CROP  P13 P13_c01.jpg scan_box=1057,1110,1261,1190 size=700x275
2026-12-02 08:32:10 UTC  CROP  P14 P14_c01.jpg scan_box=756,1224,950,1290 size=700x238
2026-12-02 08:32:10 UTC  CROP  P15 P15_c01.jpg scan_box=255,1346,549,1434 size=700x210
2026-12-02 08:32:11 UTC  CROP  P16 P16_c01.jpg scan_box=1008,1284,1199,1352 size=700x249
2026-12-02 08:32:11 UTC  CROP  P17 P17_c01.jpg scan_box=715,1364,1268,1468 size=700x132
2026-12-02 08:32:11 UTC  CROP  P18 P18_c01.jpg scan_box=838,1425,1138,1488 size=700x147
2026-12-02 08:32:11 UTC  CROP  P19 P19_c01.jpg scan_box=253,1599,577,1690 size=700x197
2026-12-02 08:32:11 UTC  CROP  P20 P20_c01.jpg scan_box=889,1521,1210,1610 size=700x194
2026-12-02 08:32:12 UTC  CROP  P21 P21_c01.jpg scan_box=438,1691,705,1767 size=700x199
2026-12-02 08:32:12 UTC  CROP  P22 P22_c01.jpg scan_box=337,1795,426,1853 size=700x456
2026-12-02 08:32:12 UTC  CROP  P23 P23_c01.jpg scan_box=1092,1750,1646,1890 size=700x177
2026-12-02 08:32:12 UTC  CROP  P23 P23_c02.jpg scan_box=1095,1960,1492,2055 size=700x168
2026-12-02 08:32:12 UTC  CROP  P24 P24_c01.jpg scan_box=15,1929,338,2108 size=700x388 on=page.jpg
2026-12-02 08:32:12 UTC  CROP  P25 P25_c01.jpg scan_box=230,2011,646,2132 size=700x204 on=G05
2026-12-02 08:32:13 UTC  CROP  P25 P25_c02.jpg scan_box=620,1999,1015,2133 size=700x237 on=G05
2026-12-02 08:33:28 UTC  CROP  P23 P23_c03.jpg scan_box=384,1801,971,1937 size=700x162
2026-12-02 08:33:28 UTC  CROP  P25 P25_c03.jpg scan_box=756,2021,871,2072 size=700x310 on=G05
2026-12-02 08:33:28 UTC  CROP  P25 P25_c04.jpg scan_box=434,2081,692,2136 size=700x149 on=G05
2026-12-02 08:34:05 UTC  READINGS  places=24 letters=48 seen_sha256=cca3158693628f392d7881044813f5dc73b7c81f0093ba7302973eb21c4853b5
2026-12-02 08:36:44 UTC  APPLY  places=24 changed=12 page_sha256=753fc453727a4369d2e3b8ddc9cac6deb71e61e1a169bab4ba2c4b59702f6962 answers_sha256=14ececa45b4d0026616a822da3b164c92cdda15027a8d0ab886e641f3bc12263 unknown_commands=0
2026-12-02 08:36:44 UTC  DONE  all conditions hold
2026-12-02 08:47:52 UTC  APPLY  places=24 changed=12 page_sha256=6bdc7d9ba68072b67d2c71d961c7010e980005239c6fa1597990bc8e33282fa9 answers_sha256=798c8ec546e3c23d560996d38359837e6a9a23760b73ba5789726f0a52473860 unknown_commands=0
2026-12-02 08:47:52 UTC  DONE  all conditions hold
2026-12-02 08:55:05 UTC  DONE  all conditions hold
```
