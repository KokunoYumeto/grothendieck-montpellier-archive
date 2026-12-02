# How the run worked: Q76_04_76_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_04_76_023

Page: cote 76, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:04 UTC  PLACES  places=25 pictures=8 his=0 placed_by_map=40
2026-12-02 11:45:48 UTC  CROP  P01 P01_c01.jpg scan_box=1237,44,1661,129 size=700x140
2026-12-02 11:45:49 UTC  CROP  P02 P02_c01.jpg scan_box=917,119,1189,184 size=700x167
2026-12-02 11:45:49 UTC  CROP  P03 P03_c01.jpg scan_box=1388,115,1567,171 size=700x219
2026-12-02 11:45:49 UTC  CROP  P04 P04_c01.jpg scan_box=1468,142,1642,187 size=700x181
2026-12-02 11:45:49 UTC  CROP  P05 P05_c01.jpg scan_box=557,161,1175,227 size=700x75
2026-12-02 11:45:49 UTC  CROP  P06 P06_c01.jpg scan_box=269,199,383,282 size=700x510
2026-12-02 11:45:50 UTC  CROP  P07 P07_c01.jpg scan_box=706,207,909,252 size=700x155
2026-12-02 11:45:50 UTC  CROP  P09 P09_c01.jpg scan_box=219,276,429,332 size=700x187 on=G02
2026-12-02 11:45:50 UTC  CROP  P10 P10_c01.jpg scan_box=292,298,483,434 size=700x498
2026-12-02 11:45:50 UTC  CROP  P12 P12_c01.jpg scan_box=402,638,618,717 size=700x256
2026-12-02 11:45:51 UTC  CROP  P15 P15_c01.jpg scan_box=802,702,1174,804 size=700x192
2026-12-02 11:45:51 UTC  CROP  P15 P15_c02.jpg scan_box=1167,691,1448,780 size=700x222
2026-12-02 11:45:51 UTC  CROP  P19 P19_c01.jpg scan_box=1076,923,1658,1008 size=700x102
2026-12-02 11:45:51 UTC  CROP  P19 P19_c02.jpg scan_box=649,1007,1569,1100 size=700x71
2026-12-02 11:45:52 UTC  CROP  P21 P21_c01.jpg scan_box=987,1108,1578,1182 size=700x88
2026-12-02 11:45:52 UTC  CROP  P22 P22_c01.jpg scan_box=690,1244,1056,1380 size=700x260
2026-12-02 11:45:52 UTC  CROP  P23 P23_c01.jpg scan_box=283,1762,476,1842 size=700x290 on=G05
2026-12-02 11:45:52 UTC  CROP  P24 P24_c01.jpg scan_box=1020,1359,1302,1448 size=700x221
2026-12-02 11:45:52 UTC  CROP  P26 P26_c01.jpg scan_box=295,1410,960,1518 size=700x114
2026-12-02 11:45:53 UTC  CROP  P27 P27_c01.jpg scan_box=323,1497,486,1582 size=700x365
2026-12-02 11:45:53 UTC  CROP  P31 P31_c01.jpg scan_box=551,1890,916,1991 size=700x194
2026-12-02 11:45:53 UTC  CROP  P33 P33_c01.jpg scan_box=903,1917,1033,1986 size=700x372
2026-12-02 11:45:53 UTC  CROP  P36 P36_c01.jpg scan_box=651,2148,769,2225 size=700x457
2026-12-02 11:45:54 UTC  CROP  P38 P38_c01.jpg scan_box=1177,2054,1660,2159 size=700x152
2026-12-02 11:45:54 UTC  CROP  P42 P42_c01.jpg scan_box=11,11,415,331 size=700x554 on=page.jpg
2026-12-02 11:45:54 UTC  CROP  P42 P42_c02.jpg scan_box=7,258,371,653 size=645x700 on=page.jpg
2026-12-02 11:45:54 UTC  CROP  P44 P44_c01.jpg scan_box=7,1406,335,1772 size=627x700 on=page.jpg
2026-12-02 11:45:54 UTC  CROP  P44 P44_c02.jpg scan_box=7,1708,335,2159 size=509x700 on=page.jpg
2026-12-02 11:48:18 UTC  CROP  P23 P23_c02.jpg scan_box=280,1416,436,1472 size=700x251 on=G04
2026-12-02 11:48:18 UTC  CROP  P41 P41_c01.jpg scan_box=1214,1317,1627,1406 size=700x151 on=G04
2026-12-02 11:49:00 UTC  READINGS  places=25 letters=50 seen_sha256=8cbc55f311e84ebfe28505ff4645c08b6b9ee58e62ba80f63f65304385847528
2026-12-02 11:51:21 UTC  CROP  P01 P01_c02.jpg scan_box=729,18,880,126 size=700x501
2026-12-02 11:53:35 UTC  APPLY  places=25 changed=10 page_sha256=9f56e20325e6c1bf51ce85fe310967d1e73e99628b97ae15e32a813747b3cf22 answers_sha256=c4c961dad99124806ab655160e29e69be0fba48b2279dfb09fa8827c3166d0a4 unknown_commands=0
2026-12-02 11:53:35 UTC  DONE  all conditions hold
2026-12-02 12:07:25 UTC  DONE  all conditions hold
2026-12-02 12:11:13 UTC  DONE  all conditions hold
```
