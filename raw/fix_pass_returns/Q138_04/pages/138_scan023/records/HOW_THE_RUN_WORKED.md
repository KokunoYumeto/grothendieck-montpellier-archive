# How the run worked: Q138_04_138_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_04_138_023

Page: cote 138, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:13 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-02 12:51:56 UTC  CROP  P01 P01_c01.jpg scan_box=198,61,422,324 size=596x700
2026-12-02 12:51:57 UTC  CROP  P02 P02_c01.jpg scan_box=991,131,1492,242 size=700x155
2026-12-02 12:51:57 UTC  CROP  P03 P03_c01.jpg scan_box=873,275,1431,368 size=700x117
2026-12-02 12:51:57 UTC  CROP  P03 P03_c02.jpg scan_box=1042,358,1344,519 size=700x373
2026-12-02 12:51:57 UTC  CROP  P05 P05_c01.jpg scan_box=1093,611,1503,715 size=700x178
2026-12-02 12:51:58 UTC  CROP  P05 P05_c02.jpg scan_box=1147,698,1665,899 size=700x272
2026-12-02 12:51:58 UTC  CROP  P05 P05_c03.jpg scan_box=1119,1051,1539,1150 size=700x165
2026-12-02 12:51:58 UTC  CROP  P06 P06_c01.jpg scan_box=80,867,394,1067 size=700x446
2026-12-02 12:51:58 UTC  CROP  P06 P06_c02.jpg scan_box=391,844,756,1069 size=700x432
2026-12-02 12:51:58 UTC  CROP  P07 P07_c01.jpg scan_box=387,1323,605,1464 size=700x453
2026-12-02 12:51:59 UTC  CROP  P07 P07_c02.jpg scan_box=733,1340,1065,1454 size=700x240
2026-12-02 12:51:59 UTC  CROP  P08 P08_c01.jpg scan_box=561,1475,870,1623 size=700x335
2026-12-02 12:51:59 UTC  CROP  P08 P08_c02.jpg scan_box=696,1589,1104,1723 size=700x230
2026-12-02 12:51:59 UTC  CROP  P09 P09_c01.jpg scan_box=1074,1521,1297,1622 size=700x317
2026-12-02 12:52:00 UTC  CROP  P11 P11_c01.jpg scan_box=234,1658,627,1758 size=700x178
2026-12-02 12:52:00 UTC  CROP  P13 P13_c01.jpg scan_box=949,1736,1198,1826 size=700x253
2026-12-02 12:52:00 UTC  CROP  P18 P18_c01.jpg scan_box=1238,656,1657,951 size=700x493 on=page.jpg
2026-12-02 12:53:35 UTC  READINGS  places=11 letters=21 seen_sha256=4d02c5ccd1d77e23049436a3dbf6f63e9e0b94a1ffc215ecc353ec6deab3406e
2026-12-02 12:56:55 UTC  CROP  P18 P18_c02.jpg scan_box=1256,717,1435,786 size=700x270 on=G03
2026-12-02 12:58:22 UTC  APPLY  places=11 changed=7 page_sha256=0e0fc16c622b1f125f5629c66ff476f73cc1d126fd89b414e9ca0fd704279d21 answers_sha256=2f0c2e65001c1bd78bb9a4e19a60ca764492b50dfa5505c75f1c036e62168e59 unknown_commands=0
2026-12-02 12:58:23 UTC  DONE  all conditions hold
2026-12-02 13:10:01 UTC  DONE  all conditions hold
2026-12-02 13:15:30 UTC  DONE  all conditions hold
```
