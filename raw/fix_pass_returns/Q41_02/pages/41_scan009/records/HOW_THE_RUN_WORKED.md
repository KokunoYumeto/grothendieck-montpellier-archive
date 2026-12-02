# How the run worked: Q41_02_41_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_02_41_009

Page: cote 41, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 23 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:52 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=33
2026-12-02 08:25:10 UTC  CROP  P02 P02_c01.jpg scan_box=651,88,988,151 size=700x131
2026-12-02 08:25:10 UTC  CROP  P03 P03_c01.jpg scan_box=724,181,971,257 size=700x215
2026-12-02 08:25:10 UTC  CROP  P04 P04_c01.jpg scan_box=1124,191,1196,243 size=700x506
2026-12-02 08:25:10 UTC  CROP  P05 P05_c01.jpg scan_box=516,224,808,297 size=700x175
2026-12-02 08:25:10 UTC  CROP  P07 P07_c01.jpg scan_box=551,356,737,420 size=700x241
2026-12-02 08:25:11 UTC  CROP  P08 P08_c01.jpg scan_box=1353,292,1625,378 size=700x221
2026-12-02 08:25:11 UTC  CROP  P10 P10_c01.jpg scan_box=488,431,873,515 size=700x153
2026-12-02 08:25:11 UTC  CROP  P11 P11_c01.jpg scan_box=1262,398,1455,484 size=700x312
2026-12-02 08:25:11 UTC  CROP  P12 P12_c01.jpg scan_box=1503,406,1635,476 size=700x371
2026-12-02 08:25:11 UTC  CROP  P13 P13_c01.jpg scan_box=482,519,795,591 size=700x161
2026-12-02 08:25:11 UTC  CROP  P14 P14_c01.jpg scan_box=1077,486,1266,568 size=700x304
2026-12-02 08:25:11 UTC  CROP  P15 P15_c01.jpg scan_box=1258,502,1331,573 size=700x681
2026-12-02 08:25:12 UTC  CROP  P16 P16_c01.jpg scan_box=348,726,644,797 size=700x168
2026-12-02 08:25:12 UTC  CROP  P17 P17_c01.jpg scan_box=741,775,929,846 size=700x264
2026-12-02 08:25:12 UTC  CROP  P18 P18_c01.jpg scan_box=655,839,859,947 size=700x371
2026-12-02 08:25:12 UTC  CROP  P20 P20_c01.jpg scan_box=1119,1135,1450,1211 size=700x161
2026-12-02 08:25:12 UTC  CROP  P21 P21_c01.jpg scan_box=860,1244,1014,1308 size=700x291
2026-12-02 08:25:12 UTC  CROP  P22 P22_c01.jpg scan_box=1228,1230,1315,1305 size=700x603
2026-12-02 08:25:12 UTC  CROP  P24 P24_c01.jpg scan_box=394,1344,462,1440 size=496x700
2026-12-02 08:25:12 UTC  CROP  P25 P25_c01.jpg scan_box=502,1347,573,1433 size=578x700
2026-12-02 08:25:13 UTC  CROP  P27 P27_c01.jpg scan_box=588,2043,767,2142 size=700x387 on=G06
2026-12-02 08:25:13 UTC  CROP  P27 P27_c02.jpg scan_box=1410,2062,1577,2140 size=700x327 on=G06
2026-12-02 08:25:13 UTC  CROP  P28 P28_c01.jpg scan_box=1175,1377,1527,1450 size=700x145 on=G05
2026-12-02 08:25:13 UTC  CROP  P29 P29_c01.jpg scan_box=707,1481,1233,1585 size=700x138
2026-12-02 08:25:13 UTC  CROP  P30 P30_c01.jpg scan_box=1257,1479,1471,1582 size=700x337
2026-12-02 08:25:13 UTC  CROP  P31 P31_c01.jpg scan_box=432,1677,605,1770 size=700x376
2026-12-02 08:25:13 UTC  CROP  P32 P32_c01.jpg scan_box=1153,1651,1255,1751 size=700x686
2026-12-02 08:25:14 UTC  CROP  P33 P33_c01.jpg scan_box=1498,1729,1659,1813 size=700x365
2026-12-02 08:26:27 UTC  READINGS  places=29 letters=58 seen_sha256=57e3001eb98dcec70ea3a3d1dbffb6f0176df6e655cc6990bafcaf4bb9a79630
2026-12-02 08:27:50 UTC  CROP  P27 P27_c03.jpg scan_box=806,2099,910,2139 size=700x269 on=G06
2026-12-02 08:27:50 UTC  CROP  P27 P27_c04.jpg scan_box=842,2044,1446,2118 size=700x86 on=G06
2026-12-02 08:29:10 UTC  APPLY  places=29 changed=4 page_sha256=01abec238de4e9f8db0e09df4a3d54b13ecaeeebfbd1044ea88acf96f17fef63 answers_sha256=26331979839f75ff23edfd87cb5b837825f91f597d1c7a743d49cdfc737954f4 unknown_commands=0
2026-12-02 08:29:10 UTC  DONE  all conditions hold
2026-12-02 09:01:44 UTC  DONE  all conditions hold
```
