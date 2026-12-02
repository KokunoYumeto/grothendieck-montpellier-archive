# How the run worked: Q161x3_02_161-3_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_02_161-3_010

Page: cote 161-3, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:50 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=40
2026-12-02 08:30:29 UTC  CROP  P01 P01_c01.jpg scan_box=1112,171,1179,263 size=510x700
2026-12-02 08:30:29 UTC  CROP  P02 P02_c01.jpg scan_box=578,307,681,373 size=700x449
2026-12-02 08:30:29 UTC  CROP  P04 P04_c01.jpg scan_box=229,444,440,529 size=700x282
2026-12-02 08:30:29 UTC  CROP  P05 P05_c01.jpg scan_box=973,459,1034,549 size=474x700
2026-12-02 08:30:29 UTC  CROP  P06 P06_c01.jpg scan_box=968,465,1060,546 size=700x616
2026-12-02 08:30:29 UTC  CROP  P08 P08_c01.jpg scan_box=1002,596,1116,674 size=700x479
2026-12-02 08:30:29 UTC  CROP  P10 P10_c01.jpg scan_box=907,655,991,712 size=700x475
2026-12-02 08:30:30 UTC  CROP  P11 P11_c01.jpg scan_box=925,717,1218,790 size=700x174
2026-12-02 08:30:30 UTC  CROP  P13 P13_c01.jpg scan_box=1565,795,1653,850 size=700x438
2026-12-02 08:30:30 UTC  CROP  P14 P14_c01.jpg scan_box=262,867,341,918 size=700x452
2026-12-02 08:30:30 UTC  CROP  P16 P16_c01.jpg scan_box=524,931,588,990 size=700x645
2026-12-02 08:30:30 UTC  CROP  P17 P17_c01.jpg scan_box=622,931,691,982 size=700x517
2026-12-02 08:30:30 UTC  CROP  P19 P19_c01.jpg scan_box=256,1065,491,1119 size=700x161
2026-12-02 08:30:31 UTC  CROP  P20 P20_c01.jpg scan_box=634,1055,723,1109 size=700x425
2026-12-02 08:30:31 UTC  CROP  P22 P22_c01.jpg scan_box=253,1130,476,1192 size=700x195
2026-12-02 08:30:31 UTC  CROP  P23 P23_c01.jpg scan_box=243,1205,323,1260 size=700x481
2026-12-02 08:30:31 UTC  CROP  P27 P27_c01.jpg scan_box=259,1336,341,1389 size=700x452
2026-12-02 08:30:31 UTC  CROP  P39 P39_c01.jpg scan_box=509,1877,711,1934 size=700x198
2026-12-02 08:30:31 UTC  CROP  P40 P40_c01.jpg scan_box=885,1841,1072,1937 size=700x359
2026-12-02 08:30:31 UTC  CROP  P43 P43_c01.jpg scan_box=31,948,237,1162 size=674x700
2026-12-02 08:30:32 UTC  CROP  P44 P44_c01.jpg scan_box=31,1077,606,1628 size=700x671 on=page.jpg
2026-12-02 08:30:32 UTC  CROP  P44 P44_c02.jpg scan_box=19,1506,523,1963 size=700x635 on=page.jpg
2026-12-02 08:30:32 UTC  CROP  P44 P44_c03.jpg scan_box=15,1883,460,2214 size=700x521 on=page.jpg
2026-12-02 08:32:51 UTC  READINGS  places=27 letters=54 seen_sha256=18c69cf113f6b1b1fadb80935f5cf83a6b1d46d4784c08a345d4b03944875395
2026-12-02 08:35:10 UTC  CROP  P07 P07_c01.jpg scan_box=547,597,845,671 size=700x174 on=G03
2026-12-02 08:35:10 UTC  CROP  P18 P18_c01.jpg scan_box=1060,920,1164,979 size=700x397
2026-12-02 08:35:10 UTC  CROP  P44 P44_c04.jpg scan_box=27,1805,425,2108 size=700x533 on=page.jpg
2026-12-02 08:35:10 UTC  CROP  P44 P44_c05.jpg scan_box=192,1482,468,1652 size=700x431 on=page.jpg
2026-12-02 08:37:20 UTC  APPLY  places=27 changed=5 page_sha256=821dc4abfc5d36295421b464811dd265caf2fa2239d9d4e10a81e7fc6b5372ec answers_sha256=f63994059b105ee705e57172a476730706965328b65e607fc63b8f0899afd1ec unknown_commands=0
2026-12-02 08:37:20 UTC  DONE  all conditions hold
2026-12-02 09:03:29 UTC  APPLY  places=27 changed=5 page_sha256=821dc4abfc5d36295421b464811dd265caf2fa2239d9d4e10a81e7fc6b5372ec answers_sha256=bf294f09cc502f29681617958e4c00ab846e4542978fc9920517163e56ad76a7 unknown_commands=0
2026-12-02 09:03:29 UTC  DONE  all conditions hold
2026-12-02 09:05:44 UTC  DONE  all conditions hold
```
