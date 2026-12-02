# How the run worked: P79_05_79_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_05_79_146

Page: cote 79, scan 146. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:00 UTC  PLACES  places=16 pictures=8 his=0 placed_by_map=22
2026-12-02 08:11:54 UTC  CROP  P04 P04_c01.jpg scan_box=1097,438,1351,544 size=700x292
2026-12-02 08:11:54 UTC  CROP  P06 P06_c01.jpg scan_box=1418,833,1598,931 size=700x381
2026-12-02 08:11:54 UTC  CROP  P07 P07_c01.jpg scan_box=567,1069,828,1154 size=700x228
2026-12-02 08:11:54 UTC  CROP  P07 P07_c02.jpg scan_box=603,1133,805,1229 size=700x333
2026-12-02 08:11:54 UTC  CROP  P07 P07_c03.jpg scan_box=1172,1034,1591,1127 size=700x155
2026-12-02 08:11:54 UTC  CROP  P09 P09_c01.jpg scan_box=1048,1182,1463,1288 size=700x179
2026-12-02 08:11:55 UTC  CROP  P10 P10_c01.jpg scan_box=232,1297,643,1450 size=700x261
2026-12-02 08:11:55 UTC  CROP  P11 P11_c01.jpg scan_box=477,1424,763,1534 size=700x269
2026-12-02 08:11:55 UTC  CROP  P11 P11_c02.jpg scan_box=912,1392,1451,1507 size=700x149
2026-12-02 08:11:55 UTC  CROP  P12 P12_c01.jpg scan_box=1276,1493,1492,1591 size=700x318
2026-12-02 08:11:55 UTC  CROP  P14 P14_c01.jpg scan_box=502,1632,635,1722 size=700x474
2026-12-02 08:11:55 UTC  CROP  P15 P15_c01.jpg scan_box=598,1706,1028,1809 size=700x168
2026-12-02 08:11:56 UTC  CROP  P16 P16_c01.jpg scan_box=1032,1810,1192,1900 size=700x394
2026-12-02 08:11:56 UTC  CROP  P19 P19_c01.jpg scan_box=1016,1911,1150,2040 size=700x674
2026-12-02 08:11:56 UTC  CROP  P20 P20_c01.jpg scan_box=524,2043,627,2126 size=700x564
2026-12-02 08:11:56 UTC  CROP  P20 P20_c02.jpg scan_box=1278,2011,1381,2103 size=700x625
2026-12-02 08:11:56 UTC  CROP  P21 P21_c01.jpg scan_box=325,2194,654,2285 size=700x194
2026-12-02 08:11:56 UTC  CROP  P23 P23_c01.jpg scan_box=3,1253,307,1732 size=444x700 on=page.jpg
2026-12-02 08:11:56 UTC  CROP  P24 P24_c01.jpg scan_box=7,2052,339,2310 size=700x544
2026-12-02 08:13:18 UTC  CROP  P23 P23_c02.jpg scan_box=7,1157,319,1421 size=700x592 on=page.jpg
2026-12-02 08:13:18 UTC  CROP  P07 P07_c04.jpg scan_box=822,1145,1109,1227 size=700x200
2026-12-02 08:14:16 UTC  READINGS  places=16 letters=32 seen_sha256=902a1031eb216aab89f86952cec04dcf0dab072a519c0720c69317eba78c2414
2026-12-02 08:14:44 UTC  CROP  P11 P11_c03.jpg scan_box=1033,1411,1131,1485 size=700x529
2026-12-02 08:17:45 UTC  APPLY  places=16 changed=8 page_sha256=208b156f0461bcd4cf9f09fe8610c991b7d56ab85ae87c2be27abe55fd07a5a1 answers_sha256=d4e2873a7d3c76a2a96f8f19ae7a710cfd8c3bc450f459e0a6fbc6128f027f9e unknown_commands=0
2026-12-02 08:17:45 UTC  DONE  all conditions hold
2026-12-02 08:32:06 UTC  READINGS  places=16 letters=32 seen_sha256=e3d21968ee160ec6830122896b08f5985d5364262b4e8fd676b4291b6a3d5e84
2026-12-02 08:32:06 UTC  APPLY  places=16 changed=8 page_sha256=208b156f0461bcd4cf9f09fe8610c991b7d56ab85ae87c2be27abe55fd07a5a1 answers_sha256=999f822d78e4c10d191394adc5c44e998414bd2ed7504986cd26bbd8f0ae90e9 unknown_commands=0
2026-12-02 08:32:06 UTC  DONE  all conditions hold
2026-12-02 08:37:08 UTC  DONE  all conditions hold
```
