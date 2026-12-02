# How the run worked: Q80_01_80_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_01_80_004

Page: cote 80, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:42 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=26
2026-12-02 12:58:27 UTC  CROP  P04 P04_c01.jpg scan_box=680,299,1010,385 size=700x182
2026-12-02 12:58:27 UTC  CROP  P05 P05_c01.jpg scan_box=746,345,1039,410 size=700x155
2026-12-02 12:58:28 UTC  CROP  P09 P09_c01.jpg scan_box=198,620,338,868 size=395x700
2026-12-02 12:58:28 UTC  CROP  P10 P10_c01.jpg scan_box=468,589,702,690 size=700x302
2026-12-02 12:58:28 UTC  CROP  P12 P12_c01.jpg scan_box=782,692,974,775 size=700x303
2026-12-02 12:58:29 UTC  CROP  P14 P14_c01.jpg scan_box=1327,772,1491,849 size=700x329
2026-12-02 12:58:29 UTC  CROP  P15 P15_c01.jpg scan_box=770,815,1200,929 size=700x186
2026-12-02 12:58:29 UTC  CROP  P18 P18_c01.jpg scan_box=975,915,1404,1029 size=700x186
2026-12-02 12:58:29 UTC  CROP  P19 P19_c01.jpg scan_box=550,1075,776,1194 size=700x369
2026-12-02 12:58:30 UTC  CROP  P19 P19_c02.jpg scan_box=1320,1074,1492,1157 size=700x338
2026-12-02 12:58:30 UTC  CROP  P20 P20_c01.jpg scan_box=204,1333,724,1406 size=700x98
2026-12-02 12:58:31 UTC  CROP  P21 P21_c01.jpg scan_box=198,1515,449,1592 size=700x215
2026-12-02 12:58:31 UTC  CROP  P21 P21_c02.jpg scan_box=949,1520,1228,1608 size=700x221
2026-12-02 12:58:31 UTC  CROP  P23 P23_c01.jpg scan_box=768,1680,857,1734 size=700x425
2026-12-02 12:58:32 UTC  CROP  P24 P24_c01.jpg scan_box=436,1754,816,1866 size=700x206
2026-12-02 12:58:32 UTC  CROP  P25 P25_c01.jpg scan_box=1119,1953,1272,2055 size=700x467
2026-12-02 12:58:33 UTC  CROP  P26 P26_c01.jpg scan_box=663,2055,1204,2142 size=700x113
2026-12-02 13:00:09 UTC  READINGS  places=15 letters=30 seen_sha256=8311972683aa36b04456eab5065a1785576bce6029c30b1b83e5662130db9102
2026-12-02 13:01:48 UTC  CROP  P12 P12_c02.jpg scan_box=382,957,491,1030 size=700x469 on=G03
2026-12-02 13:01:48 UTC  CROP  P12 P12_c03.jpg scan_box=1232,692,1318,765 size=700x594 on=G02
2026-12-02 13:01:48 UTC  CROP  X01 X01_c01.jpg scan_box=418,344,705,447 size=700x251 on=G01
2026-12-02 13:08:54 UTC  APPLY  places=15 changed=6 page_sha256=0dfae42f9f93dc072665efc0659a7aafb97469eff75db3962f0e9ec214eb3170 answers_sha256=423ef9890bc4025d9fcca223a346af1f5317d21119f28e0645c8f3e9df6b4ed8 unknown_commands=0
2026-12-02 13:08:54 UTC  DONE  all conditions hold
2026-12-02 13:27:31 UTC  DONE  all conditions hold
2026-12-02 13:28:43 UTC  DONE  all conditions hold
```
