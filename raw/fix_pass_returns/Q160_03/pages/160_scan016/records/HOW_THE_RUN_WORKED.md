# How the run worked: Q160_03_160_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_03_160_016

Page: cote 160, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:32 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=22
2026-12-02 09:11:58 UTC  CROP  P01 P01_c01.jpg scan_box=676,31,817,157 size=700x626
2026-12-02 09:11:58 UTC  CROP  P02 P02_c01.jpg scan_box=1183,84,1426,191 size=700x308
2026-12-02 09:11:59 UTC  CROP  P03 P03_c01.jpg scan_box=485,251,941,372 size=700x186
2026-12-02 09:11:59 UTC  CROP  P03 P03_c02.jpg scan_box=1157,252,1602,373 size=700x190
2026-12-02 09:11:59 UTC  CROP  P04 P04_c01.jpg scan_box=676,709,1007,837 size=700x271
2026-12-02 09:11:59 UTC  CROP  P05 P05_c01.jpg scan_box=370,854,866,940 size=700x121
2026-12-02 09:12:00 UTC  CROP  P06 P06_c01.jpg scan_box=1115,860,1255,956 size=700x480
2026-12-02 09:12:00 UTC  CROP  P08 P08_c01.jpg scan_box=510,1369,808,1509 size=700x329
2026-12-02 09:12:00 UTC  CROP  P09 P09_c01.jpg scan_box=589,1510,771,1572 size=700x238
2026-12-02 09:12:00 UTC  CROP  P10 P10_c01.jpg scan_box=898,1526,1262,1636 size=700x212
2026-12-02 09:12:01 UTC  CROP  P11 P11_c01.jpg scan_box=391,1647,529,1767 size=700x609
2026-12-02 09:12:01 UTC  CROP  P12 P12_c01.jpg scan_box=1131,1651,1482,1787 size=700x271
2026-12-02 09:12:01 UTC  CROP  P12 P12_c02.jpg scan_box=821,1784,1204,1891 size=700x196
2026-12-02 09:12:01 UTC  CROP  P13 P13_c01.jpg scan_box=1020,1914,1197,2026 size=700x443
2026-12-02 09:12:01 UTC  CROP  P15 P15_c01.jpg scan_box=683,2030,844,2110 size=700x348
2026-12-02 09:12:02 UTC  CROP  P16 P16_c01.jpg scan_box=1062,2000,1200,2123 size=700x624
2026-12-02 09:12:02 UTC  CROP  P18 P18_c01.jpg scan_box=1500,2114,1609,2182 size=700x437
2026-12-02 09:12:02 UTC  CROP  P20 P20_c01.jpg scan_box=861,2214,977,2281 size=700x404
2026-12-02 09:12:02 UTC  CROP  P21 P21_c01.jpg scan_box=1086,2214,1445,2278 size=700x125
2026-12-02 09:12:02 UTC  CROP  P22 P22_c01.jpg scan_box=658,2269,1044,2348 size=700x143
2026-12-02 09:12:03 UTC  CROP  P22 P22_c02.jpg scan_box=1108,2264,1377,2348 size=700x219
2026-12-02 09:12:42 UTC  READINGS  places=18 letters=35 seen_sha256=7413584d5f4c0364f17c40035e24d65741938793fafb7804b28b3e514cb16205
2026-12-02 09:14:51 UTC  CROP  P04 P04_c02.jpg scan_box=783,708,845,771 size=689x700
2026-12-02 09:16:46 UTC  APPLY  places=18 changed=7 page_sha256=f5e6afb681862ad14a29d5d95b9903ce84da0470962ab4953adc54ad0efa1380 answers_sha256=5609c77c5c9a4b3f021732c222043ad9974da84b635667dec85e6659830f42c1 unknown_commands=0
2026-12-02 09:16:46 UTC  DONE  all conditions hold
2026-12-02 09:17:35 UTC  DONE  all conditions hold
```
