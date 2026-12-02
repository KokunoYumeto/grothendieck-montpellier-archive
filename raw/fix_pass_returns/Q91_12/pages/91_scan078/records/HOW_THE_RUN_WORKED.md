# How the run worked: Q91_12_91_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_12_91_078

Page: cote 91, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 13:13:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:20 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-02 12:30:02 UTC  CROP  P02 P02_c01.jpg scan_box=217,256,481,342 size=700x228
2026-12-02 12:30:02 UTC  CROP  P03 P03_c01.jpg scan_box=1252,222,1649,358 size=700x240
2026-12-02 12:30:02 UTC  CROP  P04 P04_c01.jpg scan_box=611,502,780,584 size=700x340
2026-12-02 12:30:02 UTC  CROP  P05 P05_c01.jpg scan_box=921,439,1584,591 size=700x160
2026-12-02 12:30:03 UTC  CROP  P07 P07_c01.jpg scan_box=1238,573,1635,758 size=700x326
2026-12-02 12:30:03 UTC  CROP  P08 P08_c01.jpg scan_box=444,970,686,1070 size=700x289
2026-12-02 12:30:03 UTC  CROP  P09 P09_c01.jpg scan_box=698,927,1068,1069 size=700x269
2026-12-02 12:30:03 UTC  CROP  P10 P10_c01.jpg scan_box=1000,1403,1606,1540 size=700x158
2026-12-02 12:30:03 UTC  CROP  P11 P11_c01.jpg scan_box=310,1606,397,1702 size=634x700
2026-12-02 12:30:04 UTC  CROP  P13 P13_c01.jpg scan_box=704,1980,1014,2084 size=700x235
2026-12-02 12:30:04 UTC  CROP  P14 P14_c01.jpg scan_box=314,2079,481,2155 size=700x319
2026-12-02 12:30:04 UTC  CROP  P18 P18_c01.jpg scan_box=1337,2158,1521,2224 size=700x251
2026-12-02 12:31:13 UTC  READINGS  places=13 letters=25 seen_sha256=1648f0a18836c5d5caf49657504965abd07b9f2d5444caf98b44e5377b74c684
2026-12-02 12:33:17 UTC  CROP  P10 P10_c02.jpg scan_box=592,1409,982,1585 size=700x316
2026-12-02 12:33:17 UTC  CROP  P13 P13_c02.jpg scan_box=912,1985,1013,2077 size=700x638 on=G05
2026-12-02 12:33:17 UTC  CROP  X01 X01_c01.jpg scan_box=949,259,1074,346 size=700x487 on=G01
2026-12-02 12:33:17 UTC  CROP  X02 X02_c01.jpg scan_box=623,2148,1198,2211 size=700x77 on=G05
2026-12-02 12:35:05 UTC  CROP  P16 P16_c01.jpg scan_box=1226,2095,1312,2168 size=700x594
2026-12-02 12:35:06 UTC  CROP  X02 X02_c02.jpg scan_box=733,2155,1073,2200 size=700x93 on=G05
2026-12-02 12:37:25 UTC  APPLY  places=13 changed=5 page_sha256=5e9dace4ff248333b87aef8c1af187825bd3301624f8da15ac42c02b8a363d75 answers_sha256=845865c59a0dc2a7f67d4e75cfff86d1e5d8e3c4b51a261263eef1f92caf4cd6 unknown_commands=0
2026-12-02 12:37:25 UTC  DONE  all conditions hold
2026-12-02 12:43:56 UTC  APPLY  places=13 changed=5 page_sha256=4ea23726b949c1beae6bdd92d43357c3f498e0eefac31d525a3f18c2000cba79 answers_sha256=7f61219749a673f58d5778532dc2bafcb3fff011a207d4500d8cd65ac9a67238 unknown_commands=0
2026-12-02 12:43:56 UTC  DONE  all conditions hold
2026-12-02 13:09:58 UTC  APPLY  places=13 changed=5 page_sha256=4ea23726b949c1beae6bdd92d43357c3f498e0eefac31d525a3f18c2000cba79 answers_sha256=5e8dd62e3424e22293224b9fbdd619347d49d63e8ef670741cdca4478dbb20dd unknown_commands=0
2026-12-02 13:09:58 UTC  DONE  all conditions hold
2026-12-02 13:13:05 UTC  DONE  all conditions hold
```
