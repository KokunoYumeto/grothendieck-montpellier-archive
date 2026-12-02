# How the run worked: Q44_01_44_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q44_01_44_002

Page: cote 44, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:42 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=18
2026-12-02 12:30:48 UTC  CROP  P01 P01_c01.jpg scan_box=253,194,362,290 size=700x617
2026-12-02 12:30:48 UTC  CROP  P03 P03_c01.jpg scan_box=472,388,598,495 size=700x594
2026-12-02 12:30:48 UTC  CROP  P04 P04_c01.jpg scan_box=1098,320,1233,392 size=700x373
2026-12-02 12:30:48 UTC  CROP  P05 P05_c01.jpg scan_box=494,661,591,779 size=575x700
2026-12-02 12:30:49 UTC  CROP  P05 P05_c02.jpg scan_box=1028,629,1145,764 size=607x700
2026-12-02 12:30:49 UTC  CROP  P05 P05_c03.jpg scan_box=1285,622,1426,763 size=700x700
2026-12-02 12:30:49 UTC  CROP  P09 P09_c01.jpg scan_box=295,1560,436,1685 size=700x621
2026-12-02 12:30:49 UTC  CROP  P09 P09_c02.jpg scan_box=567,1553,744,1691 size=700x546
2026-12-02 12:30:49 UTC  CROP  P09 P09_c03.jpg scan_box=951,1580,1041,1661 size=700x630
2026-12-02 12:30:49 UTC  CROP  P11 P11_c01.jpg scan_box=422,1806,554,1881 size=700x398 on=G04
2026-12-02 12:30:50 UTC  CROP  P14 P14_c01.jpg scan_box=701,2052,1149,2114 size=700x97
2026-12-02 12:30:50 UTC  CROP  P16 P16_c01.jpg scan_box=1482,2045,1669,2120 size=700x281
2026-12-02 12:30:50 UTC  CROP  P18 P18_c01.jpg scan_box=984,2088,1197,2148 size=700x197
2026-12-02 12:30:50 UTC  CROP  P19 P19_c01.jpg scan_box=1519,72,1623,165 size=700x626
2026-12-02 12:30:50 UTC  CROP  P23 P23_c01.jpg scan_box=15,1838,211,2049 size=650x700 on=G04
2026-12-02 12:30:50 UTC  CROP  P24 P24_c01.jpg scan_box=20,2046,201,2139 size=700x360 on=G04
2026-12-02 12:32:23 UTC  READINGS  places=12 letters=21 seen_sha256=ff0e485b87b383bba6cd09d43aa097299901bd1fb737835615ab1f80b91233e8
2026-12-02 12:35:52 UTC  APPLY  places=12 changed=10 page_sha256=fa1da6f389d33fd62b04aeba79e35af72ca947a035f3587a9c864665b883f8fe answers_sha256=57f1600ae495350903fb6c8e79a7531259087f3a71f6c6366a971a1302eeed09 unknown_commands=2
2026-12-02 12:35:52 UTC  DONE  all conditions hold
2026-12-02 12:37:05 UTC  DONE  all conditions hold
2026-12-02 13:03:44 UTC  APPLY  places=12 changed=10 page_sha256=29b4410ffea485b39f17a7e2c10981736de8510c0273faf30caacda758f57f9c answers_sha256=c2e2af6c10fc77fdf24171c9b08d2afd26e4f6b1039428fa261adb37a0fb2201 unknown_commands=0
2026-12-02 13:03:45 UTC  DONE  all conditions hold
2026-12-02 13:04:47 UTC  DONE  all conditions hold
```
