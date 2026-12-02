# How the run worked: Q55_01_55_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_01_55_006

Page: cote 55, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:31:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:50 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=30
2026-12-02 09:15:21 UTC  CROP  P02 P02_c01.jpg scan_box=1172,114,1676,204 size=700x125
2026-12-02 09:15:21 UTC  CROP  P03 P03_c01.jpg scan_box=412,238,804,298 size=700x107
2026-12-02 09:15:21 UTC  CROP  P06 P06_c01.jpg scan_box=390,288,559,378 size=700x373
2026-12-02 09:15:22 UTC  CROP  P07 P07_c01.jpg scan_box=616,292,1193,377 size=700x103
2026-12-02 09:15:22 UTC  CROP  P08 P08_c01.jpg scan_box=1385,299,1598,374 size=700x246
2026-12-02 09:15:22 UTC  CROP  P09 P09_c01.jpg scan_box=364,385,605,477 size=700x267
2026-12-02 09:15:22 UTC  CROP  P10 P10_c01.jpg scan_box=488,382,627,438 size=700x282
2026-12-02 09:15:22 UTC  CROP  P11 P11_c01.jpg scan_box=892,385,1158,466 size=700x213
2026-12-02 09:15:22 UTC  CROP  P12 P12_c01.jpg scan_box=399,453,1134,523 size=700x67
2026-12-02 09:15:23 UTC  CROP  P13 P13_c01.jpg scan_box=825,497,1161,579 size=700x171
2026-12-02 09:15:23 UTC  CROP  P14 P14_c01.jpg scan_box=648,603,1165,717 size=700x154
2026-12-02 09:15:23 UTC  CROP  P17 P17_c01.jpg scan_box=1089,1160,1332,1247 size=700x251
2026-12-02 09:15:23 UTC  CROP  P20 P20_c01.jpg scan_box=1124,1615,1333,1704 size=700x298
2026-12-02 09:15:23 UTC  CROP  P21 P21_c01.jpg scan_box=650,1734,810,1837 size=700x451
2026-12-02 09:15:23 UTC  CROP  P23 P23_c01.jpg scan_box=1064,1764,1297,1840 size=700x228
2026-12-02 09:15:24 UTC  CROP  P24 P24_c01.jpg scan_box=1136,1822,1477,1873 size=700x105 on=G04
2026-12-02 09:15:24 UTC  CROP  P25 P25_c01.jpg scan_box=724,1869,1064,1932 size=700x130
2026-12-02 09:15:24 UTC  CROP  P27 P27_c01.jpg scan_box=451,1976,547,2056 size=700x583
2026-12-02 09:15:24 UTC  CROP  P28 P28_c01.jpg scan_box=1099,1952,1474,2040 size=700x164
2026-12-02 09:15:24 UTC  CROP  P29 P29_c01.jpg scan_box=1473,1960,1621,2027 size=700x317
2026-12-02 09:15:24 UTC  CROP  P30 P30_c01.jpg scan_box=457,2085,570,2172 size=700x539
2026-12-02 09:15:25 UTC  CROP  P31 P31_c01.jpg scan_box=27,777,440,1206 size=674x700 on=page.jpg
2026-12-02 09:15:25 UTC  CROP  P31 P31_c02.jpg scan_box=27,388,424,829 size=630x700 on=page.jpg
2026-12-02 09:15:25 UTC  CROP  P31 P31_c03.jpg scan_box=27,23,409,436 size=647x700 on=page.jpg
2026-12-02 09:17:45 UTC  CROP  P31 P31_c04.jpg scan_box=318,310,432,664 size=225x700 on=page.jpg
2026-12-02 09:18:29 UTC  READINGS  places=22 letters=44 seen_sha256=52add640ac242667b6bbbc3a0a00ce178170e0a54b34cd9c8cfd0aed4649bc13
2026-12-02 09:28:10 UTC  CROP  P14 P14_c02.jpg scan_box=629,130,1149,209 size=700x106 on=G01
2026-12-02 09:30:07 UTC  APPLY  places=22 changed=8 page_sha256=5022eb19a4138e75e3bbfc17b26e04549befc6722437741fb10e8a86849dd2aa answers_sha256=095e21fb5a514f797c79aff2f88669419f700baf3072992928d9a41bdb4c6b3e unknown_commands=0
2026-12-02 09:30:07 UTC  DONE  all conditions hold
2026-12-02 09:31:26 UTC  DONE  all conditions hold
```
