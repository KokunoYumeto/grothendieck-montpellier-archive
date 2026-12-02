# How the run worked: Q130_05_130_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_05_130_038

Page: cote 130, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:33 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=21
2026-12-02 12:43:28 UTC  CROP  P01 P01_c01.jpg scan_box=720,79,1072,159 size=700x159
2026-12-02 12:43:29 UTC  CROP  P03 P03_c01.jpg scan_box=887,368,1105,476 size=700x347
2026-12-02 12:43:30 UTC  CROP  P08 P08_c01.jpg scan_box=451,1050,598,1131 size=700x386
2026-12-02 12:43:30 UTC  CROP  P11 P11_c01.jpg scan_box=1296,1276,1427,1351 size=700x401
2026-12-02 12:43:30 UTC  CROP  P14 P14_c01.jpg scan_box=884,1529,1020,1641 size=700x576
2026-12-02 12:43:31 UTC  CROP  P15 P15_c01.jpg scan_box=1406,1515,1627,1653 size=700x437
2026-12-02 12:43:32 UTC  CROP  P18 P18_c01.jpg scan_box=613,1777,940,1895 size=700x253
2026-12-02 12:43:32 UTC  CROP  P20 P20_c01.jpg scan_box=925,2013,1138,2093 size=700x263
2026-12-02 12:43:33 UTC  CROP  P21 P21_c01.jpg scan_box=1026,2084,1178,2127 size=700x198
2026-12-02 12:45:05 UTC  CROP  P08 P08_c02.jpg scan_box=959,939,1092,1014 size=700x395
2026-12-02 12:45:06 UTC  CROP  P22 P22_c01.jpg scan_box=3,906,324,1253 size=648x700 on=page.jpg
2026-12-02 12:45:06 UTC  CROP  P22 P22_c02.jpg scan_box=241,1262,390,1442 size=579x700
2026-12-02 12:45:07 UTC  CROP  P23 P23_c01.jpg scan_box=93,1912,199,2024 size=662x700
2026-12-02 12:45:08 UTC  CROP  P23 P23_c02.jpg scan_box=209,1350,389,1571 size=570x700
2026-12-02 12:46:07 UTC  READINGS  places=12 letters=24 seen_sha256=d4df50879c2520c48391108f88559ea30828bdabaaee07a5ea2e91a7c4965846
2026-12-02 12:48:29 UTC  CROP  P01 P01_c02.jpg scan_box=821,529,964,651 size=700x597
2026-12-02 12:48:30 UTC  CROP  P23 P23_c03.jpg scan_box=160,1490,351,1757 size=501x700
2026-12-02 12:50:05 UTC  APPLY  places=12 changed=6 page_sha256=084ee5bb7b1ff63036f60ec38ef8db27148562b03ee9df4cf1c245a7068f2efc answers_sha256=03de2a706dc8d352162b0aeddc823b5eaac0e983d9dd84b348920885f5cd8a27 unknown_commands=0
2026-12-02 12:50:05 UTC  DONE  all conditions hold
2026-12-02 13:07:15 UTC  DONE  all conditions hold
```
