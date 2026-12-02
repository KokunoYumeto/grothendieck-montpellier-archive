# How the run worked: Q127_03_127_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_03_127_016

Page: cote 127, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:32 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-02 12:28:00 UTC  CROP  P01 P01_c01.jpg scan_box=567,224,858,311 size=700x209
2026-12-02 12:28:01 UTC  CROP  P02 P02_c01.jpg scan_box=1057,225,1230,305 size=700x324
2026-12-02 12:28:01 UTC  CROP  P04 P04_c01.jpg scan_box=1277,405,1359,482 size=700x657
2026-12-02 12:28:01 UTC  CROP  P05 P05_c01.jpg scan_box=1025,475,1194,558 size=700x344
2026-12-02 12:28:01 UTC  CROP  P07 P07_c01.jpg scan_box=163,539,671,671 size=700x182
2026-12-02 12:28:01 UTC  CROP  P08 P08_c01.jpg scan_box=1391,691,1534,769 size=700x382
2026-12-02 12:28:02 UTC  CROP  P09 P09_c01.jpg scan_box=983,765,1313,905 size=700x297
2026-12-02 12:28:02 UTC  CROP  P10 P10_c01.jpg scan_box=566,1034,801,1155 size=700x360
2026-12-02 12:28:02 UTC  CROP  P11 P11_c01.jpg scan_box=172,1245,481,1414 size=700x383
2026-12-02 12:28:02 UTC  CROP  P11 P11_c02.jpg scan_box=912,1333,1200,1483 size=700x365
2026-12-02 12:28:02 UTC  CROP  P11 P11_c03.jpg scan_box=1224,1334,1570,1467 size=700x269
2026-12-02 12:28:03 UTC  CROP  P12 P12_c01.jpg scan_box=550,1571,837,1757 size=700x454
2026-12-02 12:28:03 UTC  CROP  P13 P13_c01.jpg scan_box=989,1576,1247,1712 size=700x369
2026-12-02 12:28:03 UTC  CROP  P13 P13_c02.jpg scan_box=854,1723,1070,1849 size=700x408 on=G05
2026-12-02 12:28:03 UTC  CROP  P15 P15_c01.jpg scan_box=1435,1785,1662,1897 size=700x345
2026-12-02 12:28:04 UTC  CROP  P20 P20_c01.jpg scan_box=1393,746,1668,975 size=700x583
2026-12-02 12:29:14 UTC  CROP  P11 P11_c04.jpg scan_box=1237,1232,1331,1315 size=700x618
2026-12-02 12:29:14 UTC  CROP  P20 P20_c02.jpg scan_box=1511,830,1630,922 size=700x541
2026-12-02 12:30:11 UTC  READINGS  places=13 letters=26 seen_sha256=c4decefcabd3a96e7ee2ed5184cdaddccd9bc3680c3709117cc1eaa693a48c81
2026-12-02 12:33:04 UTC  APPLY  places=13 changed=7 page_sha256=6895e84985fc2dd620686150774047ebb0c3866e9e4c153ab5f7f9ba1d0e9897 answers_sha256=ab836d4703ba28a3551f845a92abecb6748697a2c2dbbbb8cf6703f44610a005 unknown_commands=0
2026-12-02 12:33:04 UTC  DONE  all conditions hold
2026-12-02 12:41:43 UTC  APPLY  places=13 changed=7 page_sha256=2ec0b3d12726b7960162906e57cb47cf36d8648ce2982f9ea106146206943fa5 answers_sha256=1d46e14af1c292a38adf44c736aceed6ed783c90eeeb49b921be124c8e8bd137 unknown_commands=0
2026-12-02 12:41:43 UTC  DONE  all conditions hold
2026-12-02 12:48:07 UTC  DONE  all conditions hold
```
