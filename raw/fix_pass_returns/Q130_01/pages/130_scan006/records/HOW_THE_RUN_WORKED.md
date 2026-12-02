# How the run worked: Q130_01_130_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_01_130_006

Page: cote 130, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:01 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-02 12:38:00 UTC  CROP  P01 P01_c01.jpg scan_box=366,33,784,128 size=700x159
2026-12-02 12:38:00 UTC  CROP  P03 P03_c01.jpg scan_box=786,162,1131,236 size=700x150
2026-12-02 12:38:01 UTC  CROP  P04 P04_c01.jpg scan_box=495,239,693,309 size=700x247
2026-12-02 12:38:01 UTC  CROP  P04 P04_c02.jpg scan_box=728,238,949,311 size=700x231
2026-12-02 12:38:01 UTC  CROP  P04 P04_c03.jpg scan_box=1088,231,1383,316 size=700x202
2026-12-02 12:38:01 UTC  CROP  P07 P07_c01.jpg scan_box=450,708,555,771 size=700x420
2026-12-02 12:38:01 UTC  CROP  P08 P08_c01.jpg scan_box=722,659,936,733 size=700x242
2026-12-02 12:38:02 UTC  CROP  P08 P08_c02.jpg scan_box=961,654,1193,743 size=700x269
2026-12-02 12:38:02 UTC  CROP  P14 P14_c01.jpg scan_box=595,1385,867,1465 size=700x206
2026-12-02 12:38:02 UTC  CROP  P15 P15_c01.jpg scan_box=765,1980,1375,2070 size=700x103
2026-12-02 12:38:47 UTC  READINGS  places=8 letters=15 seen_sha256=ff4ad891e5bdfdf7bf9969ec04db1823a6d666ed596481c1cdd37e356fc4ba6a
2026-12-02 12:39:49 UTC  CROP  X01 X01_c01.jpg scan_box=664,428,1172,511 size=700x114 on=G01
2026-12-02 12:41:16 UTC  APPLY  places=8 changed=5 page_sha256=1ebed16fde924d3527114456935c03d910713df4d6369bb746857b28a7acbdb5 answers_sha256=91baab6b8f8ac149ab9a308b90d4b0726e3f8db2a0dacf30cfcdc0eda8262f86 unknown_commands=0
2026-12-02 12:41:16 UTC  DONE  all conditions hold
2026-12-02 12:54:00 UTC  DONE  all conditions hold
```
