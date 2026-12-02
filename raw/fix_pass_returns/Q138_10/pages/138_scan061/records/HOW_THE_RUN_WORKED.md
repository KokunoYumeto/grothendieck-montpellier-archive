# How the run worked: Q138_10_138_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_10_138_061

Page: cote 138, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:26 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=22
2026-12-02 13:00:24 UTC  CROP  P01 P01_c01.jpg scan_box=345,200,516,274 size=700x303
2026-12-02 13:00:24 UTC  CROP  P02 P02_c01.jpg scan_box=432,296,675,376 size=700x230
2026-12-02 13:00:25 UTC  CROP  P04 P04_c01.jpg scan_box=438,482,649,559 size=700x255
2026-12-02 13:00:25 UTC  CROP  P05 P05_c01.jpg scan_box=1011,531,1381,632 size=700x191
2026-12-02 13:00:25 UTC  CROP  P06 P06_c01.jpg scan_box=693,700,886,807 size=700x388
2026-12-02 13:00:25 UTC  CROP  P06 P06_c02.jpg scan_box=1068,687,1427,815 size=700x250
2026-12-02 13:00:26 UTC  CROP  P09 P09_c01.jpg scan_box=1103,1138,1279,1220 size=700x326
2026-12-02 13:00:26 UTC  CROP  P11 P11_c01.jpg scan_box=385,1277,779,1396 size=700x211
2026-12-02 13:00:26 UTC  CROP  P16 P16_c01.jpg scan_box=610,1683,902,1784 size=700x242
2026-12-02 13:00:26 UTC  CROP  P18 P18_c01.jpg scan_box=281,1942,395,2032 size=700x553
2026-12-02 13:00:27 UTC  CROP  P20 P20_c01.jpg scan_box=860,2097,1141,2216 size=700x296
2026-12-02 13:00:27 UTC  CROP  P20 P20_c02.jpg scan_box=1200,2101,1451,2204 size=700x287
2026-12-02 13:00:27 UTC  CROP  P22 P22_c01.jpg scan_box=288,2284,446,2338 size=700x239
2026-12-02 13:01:55 UTC  READINGS  places=11 letters=21 seen_sha256=c640ba691fc582f162b771ce2f1ac80b177d5e6892f568ac1bf6bc4453a3eac2
2026-12-02 13:03:08 UTC  CROP  P06 P06_c03.jpg scan_box=1315,684,1427,815 size=598x700
2026-12-02 13:03:08 UTC  CROP  X01 X01_c01.jpg scan_box=101,810,526,901 size=700x150 on=G02
2026-12-02 13:03:08 UTC  CROP  X02 X02_c01.jpg scan_box=505,1507,705,1594 size=700x304 on=G03
2026-12-02 13:05:53 UTC  APPLY  places=11 changed=6 page_sha256=26bf9553f5d675e17222ba48408cb8962360fea7dc39addcfddb3824835b6777 answers_sha256=487aa8f4baab9dc5b610a8d142ef7d6ee0847433efda532e412556dda1604465 unknown_commands=0
2026-12-02 13:05:53 UTC  DONE  all conditions hold
2026-12-02 13:23:43 UTC  DONE  all conditions hold
2026-12-02 13:26:28 UTC  DONE  all conditions hold
```
