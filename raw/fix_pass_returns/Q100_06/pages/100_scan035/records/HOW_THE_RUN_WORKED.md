# How the run worked: Q100_06_100_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_06_100_035

Page: cote 100, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:44 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=40
2026-12-02 08:45:37 UTC  CROP  P02 P02_c01.jpg scan_box=874,110,1323,164 size=700x84
2026-12-02 08:45:37 UTC  CROP  P02 P02_c02.jpg scan_box=223,149,673,194 size=700x70
2026-12-02 08:45:37 UTC  CROP  P02 P02_c03.jpg scan_box=295,219,457,278 size=700x255
2026-12-02 08:45:37 UTC  CROP  P03 P03_c01.jpg scan_box=787,289,882,345 size=700x413
2026-12-02 08:45:38 UTC  CROP  P04 P04_c01.jpg scan_box=259,378,457,435 size=700x202
2026-12-02 08:45:38 UTC  CROP  P05 P05_c01.jpg scan_box=500,345,635,414 size=700x358
2026-12-02 08:45:38 UTC  CROP  P06 P06_c01.jpg scan_box=787,351,955,428 size=700x321
2026-12-02 08:45:38 UTC  CROP  P07 P07_c01.jpg scan_box=1030,343,1578,421 size=700x100
2026-12-02 08:45:38 UTC  CROP  P08 P08_c01.jpg scan_box=246,454,791,527 size=700x94
2026-12-02 08:45:38 UTC  CROP  P12 P12_c01.jpg scan_box=1378,600,1480,661 size=700x419
2026-12-02 08:45:38 UTC  CROP  P13 P13_c01.jpg scan_box=1002,671,1112,746 size=700x477
2026-12-02 08:45:39 UTC  CROP  P14 P14_c01.jpg scan_box=248,768,327,852 size=658x700
2026-12-02 08:45:39 UTC  CROP  P17 P17_c01.jpg scan_box=1387,990,1601,1063 size=700x239
2026-12-02 08:45:39 UTC  CROP  P20 P20_c01.jpg scan_box=1016,1083,1124,1175 size=700x596
2026-12-02 08:45:39 UTC  CROP  P21 P21_c01.jpg scan_box=1201,1080,1313,1163 size=700x519
2026-12-02 08:45:39 UTC  CROP  P22 P22_c01.jpg scan_box=1335,1084,1460,1145 size=700x342
2026-12-02 08:45:39 UTC  CROP  P29 P29_c01.jpg scan_box=1274,1338,1374,1404 size=700x462
2026-12-02 08:45:39 UTC  CROP  P31 P31_c01.jpg scan_box=1431,1513,1606,1593 size=700x320
2026-12-02 08:45:40 UTC  CROP  P32 P32_c01.jpg scan_box=1050,1609,1242,1682 size=700x266
2026-12-02 08:45:40 UTC  CROP  P33 P33_c01.jpg scan_box=391,1710,603,1789 size=700x261
2026-12-02 08:46:57 UTC  READINGS  places=18 letters=36 seen_sha256=b1ccf97e09eb9154aaf250d00ac3c95014f6b1b018cc3e24b5a1d82324f7cde7
2026-12-02 08:49:24 UTC  APPLY  places=18 changed=6 page_sha256=cd000940fc887fb86f52d150b0e836201c473e1e5f7f7e63b61b62920483a649 answers_sha256=cf724262976d88491314c59a8e927b3be54277215c77669eedd0e0acdf9cbb0c unknown_commands=0
2026-12-02 08:49:24 UTC  DONE  all conditions hold
2026-12-02 09:18:28 UTC  DONE  all conditions hold
2026-12-02 09:19:55 UTC  DONE  all conditions hold
```
