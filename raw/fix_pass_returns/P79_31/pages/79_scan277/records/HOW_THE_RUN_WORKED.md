# How the run worked: P79_31_79_277

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_31_79_277

Page: cote 79, scan 277. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:15 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=35
2026-12-01 18:42:38 UTC  CROP  P01 P01_c01.jpg scan_box=737,17,1002,106 size=700x235
2026-12-01 18:42:39 UTC  CROP  P02 P02_c01.jpg scan_box=513,102,864,199 size=700x193
2026-12-01 18:42:39 UTC  CROP  P02 P02_c02.jpg scan_box=947,103,1295,208 size=700x211
2026-12-01 18:42:39 UTC  CROP  P03 P03_c01.jpg scan_box=1159,215,1553,291 size=700x135
2026-12-01 18:42:40 UTC  CROP  P04 P04_c01.jpg scan_box=1315,488,1597,623 size=700x335
2026-12-01 18:42:40 UTC  CROP  P06 P06_c01.jpg scan_box=1189,799,1640,896 size=700x151
2026-12-01 18:42:40 UTC  CROP  P06 P06_c02.jpg scan_box=1073,889,1533,989 size=700x152
2026-12-01 18:42:41 UTC  CROP  P08 P08_c01.jpg scan_box=441,1096,1024,1216 size=700x144
2026-12-01 18:42:41 UTC  CROP  P08 P08_c02.jpg scan_box=1079,1061,1671,1182 size=700x143 on=G03
2026-12-01 18:42:41 UTC  CROP  P08 P08_c03.jpg scan_box=1071,1173,1661,1369 size=700x233 on=G03
2026-12-01 18:42:41 UTC  CROP  P10 P10_c01.jpg scan_box=427,1373,684,1478 size=700x286
2026-12-01 18:42:42 UTC  CROP  P13 P13_c01.jpg scan_box=919,1443,1040,1508 size=700x376
2026-12-01 18:42:42 UTC  CROP  P15 P15_c01.jpg scan_box=1396,1433,1527,1518 size=700x454
2026-12-01 18:42:43 UTC  CROP  P20 P20_c01.jpg scan_box=766,1616,866,1721 size=667x700
2026-12-01 18:42:44 UTC  CROP  P21 P21_c01.jpg scan_box=1180,1598,1384,1673 size=700x257
2026-12-01 18:42:45 UTC  CROP  P26 P26_c01.jpg scan_box=1260,1912,1630,1991 size=700x149
2026-12-01 18:42:45 UTC  CROP  P28 P28_c01.jpg scan_box=533,2013,622,2068 size=700x433
2026-12-01 18:42:46 UTC  CROP  P29 P29_c01.jpg scan_box=674,1995,1185,2081 size=700x118
2026-12-01 18:42:46 UTC  CROP  P31 P31_c01.jpg scan_box=1143,2073,1528,2178 size=700x191
2026-12-01 18:42:47 UTC  CROP  P33 P33_c01.jpg scan_box=882,2265,959,2314 size=700x445
2026-12-01 18:42:47 UTC  CROP  P35 P35_c01.jpg scan_box=868,2291,1080,2348 size=700x188
2026-12-01 18:43:44 UTC  CROP  P36 P36_c01.jpg scan_box=44,967,603,1300 size=700x417 on=G03
2026-12-01 18:43:44 UTC  CROP  P36 P36_c02.jpg scan_box=42,1162,598,1488 size=700x410 on=G03
2026-12-01 18:43:45 UTC  CROP  P36 P36_c03.jpg scan_box=44,1322,580,1620 size=700x389 on=G03
2026-12-01 18:43:47 UTC  CROP  P08 P08_c04.jpg scan_box=1084,1071,1463,1176 size=700x194 on=G03
2026-12-02 08:00:41 UTC  READINGS  places=21 letters=42 seen_sha256=bb08bc2351430a73e23c40bcd8a5dc3e3b66446284adfe09e92d316d0743aa21
2026-12-02 08:01:59 UTC  CROP  P36 P36_c04.jpg scan_box=144,1479,361,1636 size=700x506
2026-12-02 08:07:53 UTC  APPLY  places=21 changed=6 page_sha256=d47c9e991fec911b1462a170037893576706ca4bb315e2cd0303b46a9c0bc644 answers_sha256=5c96823bc46371e94d6e62ca298526c0494c5e9316f9c465d09525e1c6f64a97 unknown_commands=0
2026-12-02 08:07:53 UTC  DONE  all conditions hold
2026-12-02 08:33:15 UTC  DONE  all conditions hold
```
