# How the run worked: Q53s_01_53_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q53s_01_53_011

Page: cote 53, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 6 |
| low | 7 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:04:03 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=39
2026-12-02 16:05:30 UTC  CROP  P01 P01_c01.jpg scan_box=211,191,276,244 size=700x571
2026-12-02 16:05:31 UTC  CROP  P02 P02_c01.jpg scan_box=402,175,516,251 size=700x467
2026-12-02 16:05:31 UTC  CROP  P03 P03_c01.jpg scan_box=558,194,728,251 size=700x235
2026-12-02 16:05:31 UTC  CROP  P04 P04_c01.jpg scan_box=892,270,1009,328 size=700x347
2026-12-02 16:05:31 UTC  CROP  P05 P05_c01.jpg scan_box=787,342,1018,413 size=700x215
2026-12-02 16:05:31 UTC  CROP  P07 P07_c01.jpg scan_box=995,481,1061,523 size=700x445
2026-12-02 16:05:31 UTC  CROP  P09 P09_c01.jpg scan_box=549,605,768,714 size=700x348
2026-12-02 16:05:32 UTC  CROP  P13 P13_c01.jpg scan_box=282,735,663,787 size=700x96
2026-12-02 16:05:32 UTC  CROP  P14 P14_c01.jpg scan_box=889,758,1339,828 size=700x109
2026-12-02 16:05:32 UTC  CROP  P16 P16_c01.jpg scan_box=1212,850,1635,934 size=700x139
2026-12-02 16:05:32 UTC  CROP  P17 P17_c01.jpg scan_box=279,993,467,1037 size=700x164
2026-12-02 16:05:32 UTC  CROP  P18 P18_c01.jpg scan_box=674,1112,1044,1193 size=700x153
2026-12-02 16:05:32 UTC  CROP  P19 P19_c01.jpg scan_box=600,1196,637,1250 size=480x700
2026-12-02 16:05:33 UTC  CROP  P20 P20_c01.jpg scan_box=648,1183,831,1248 size=700x249
2026-12-02 16:05:33 UTC  CROP  P22 P22_c01.jpg scan_box=1469,1198,1537,1249 size=700x525
2026-12-02 16:05:33 UTC  CROP  P23 P23_c01.jpg scan_box=1534,1194,1594,1249 size=700x642
2026-12-02 16:05:33 UTC  CROP  P26 P26_c01.jpg scan_box=507,1337,841,1421 size=700x176
2026-12-02 16:05:33 UTC  CROP  P27 P27_c01.jpg scan_box=719,1425,925,1569 size=700x489
2026-12-02 16:05:34 UTC  CROP  P28 P28_c01.jpg scan_box=866,1331,1171,1402 size=700x163
2026-12-02 16:05:34 UTC  CROP  P31 P31_c01.jpg scan_box=968,1490,1311,1569 size=700x161
2026-12-02 16:05:34 UTC  CROP  P32 P32_c01.jpg scan_box=819,1603,1012,1684 size=700x294
2026-12-02 16:05:34 UTC  CROP  P37 P37_c01.jpg scan_box=1353,2033,1489,2097 size=700x329
2026-12-02 16:05:34 UTC  CROP  P39 P39_c01.jpg scan_box=621,2112,764,2162 size=700x245
2026-12-02 16:22:08 UTC  CROP  X01 X01_c01.jpg scan_box=1017,345,1242,410 size=700x202 on=G01
2026-12-02 16:22:08 UTC  CROP  P12 P12_c01.jpg scan_box=1087,598,1344,677 size=700x215 on=G02
2026-12-02 16:22:08 UTC  CROP  P05 P05_c02.jpg scan_box=1021,274,1135,324 size=700x307 on=G01
2026-12-02 16:23:01 UTC  READINGS  places=23 letters=28 seen_sha256=719a61e1c23ee21d8e26e668e57afd299abd9135fa48384e759b1c1d16d45c65
2026-12-02 16:25:09 UTC  CROP  P35 P35_c01.jpg scan_box=1418,1974,1657,2028 size=700x158 on=G06
2026-12-02 16:27:16 UTC  APPLY  places=23 changed=6 page_sha256=cd771aa230d878ee75b076f2413fe5eed1f72c0443e4683dc0fa64b92c2a14a8 answers_sha256=6b32065eafc481d1b71ba16e34e4185c5c0c09c2c9e3859e0245b647650ff472 unknown_commands=0
2026-12-02 16:27:16 UTC  DONE  all conditions hold
2026-12-02 16:28:18 UTC  DONE  all conditions hold
```
