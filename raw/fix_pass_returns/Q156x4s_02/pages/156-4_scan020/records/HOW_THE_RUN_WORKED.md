# How the run worked: Q156x4s_02_156-4_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_02_156-4_020

Page: cote 156-4, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:21 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=11
2026-12-02 15:48:19 UTC  CROP  P01 P01_c01.jpg scan_box=881,225,1151,291 size=700x171
2026-12-02 15:48:20 UTC  CROP  P02 P02_c01.jpg scan_box=358,400,412,488 size=430x700
2026-12-02 15:48:20 UTC  CROP  P03 P03_c01.jpg scan_box=279,1096,352,1174 size=655x700
2026-12-02 15:48:20 UTC  CROP  P07 P07_c01.jpg scan_box=976,1444,1064,1539 size=648x700
2026-12-02 15:48:20 UTC  CROP  P08 P08_c01.jpg scan_box=1006,1714,1310,1830 size=700x267
2026-12-02 15:48:20 UTC  CROP  P09 P09_c01.jpg scan_box=257,1861,780,1959 size=700x131
2026-12-02 15:48:20 UTC  CROP  P12 P12_c01.jpg scan_box=1537,1179,1669,1322 size=646x700 on=page.jpg
2026-12-02 15:48:21 UTC  CROP  X01 X01_c01.jpg scan_box=260,1939,707,2029 size=700x141 on=G03
2026-12-02 15:49:46 UTC  READINGS  places=7 letters=9 seen_sha256=92b5d5fc75cf9d0b6a8aaf0b35a50962ed8ad4b6ec20288580bd4de85429a511
2026-12-02 15:50:30 UTC  CROP  X02 X02_c01.jpg scan_box=765,1927,1074,2000 size=700x165 on=G03
2026-12-02 15:51:44 UTC  APPLY  places=7 changed=4 page_sha256=f77505a7cf9fb8d0d0d9e04bb97f755e70cd7a8f324764655394574701fa705a answers_sha256=8c735641998c59d6459db4ee67e190259abb04516abd66ebc49f9807f66cdb7d unknown_commands=0
2026-12-02 15:51:44 UTC  DONE  all conditions hold
```
