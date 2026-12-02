# How the run worked: Q128_03_128_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_03_128_013

Page: cote 128, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:17:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:32 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-02 12:39:30 UTC  CROP  P01 P01_c01.jpg scan_box=1179,221,1264,269 size=700x395
2026-12-02 12:39:31 UTC  CROP  P04 P04_c01.jpg scan_box=531,636,602,696 size=700x592
2026-12-02 12:39:31 UTC  CROP  P06 P06_c01.jpg scan_box=779,724,1029,815 size=700x255
2026-12-02 12:39:32 UTC  CROP  P07 P07_c01.jpg scan_box=1473,701,1547,759 size=700x549
2026-12-02 12:39:32 UTC  CROP  P09 P09_c01.jpg scan_box=627,1221,922,1301 size=700x190
2026-12-02 12:39:32 UTC  CROP  P09 P09_c02.jpg scan_box=903,1223,1165,1305 size=700x219
2026-12-02 12:39:33 UTC  CROP  P10 P10_c01.jpg scan_box=679,1338,897,1424 size=700x276
2026-12-02 12:39:34 UTC  CROP  P14 P14_c01.jpg scan_box=671,1729,881,1822 size=700x310
2026-12-02 12:39:34 UTC  CROP  P15 P15_c01.jpg scan_box=1422,1700,1550,1771 size=700x388
2026-12-02 12:39:35 UTC  CROP  P16 P16_c01.jpg scan_box=1343,1802,1635,1884 size=700x197
2026-12-02 12:40:37 UTC  READINGS  places=9 letters=17 seen_sha256=83e7e39be7344486af9aa6d1e967536b925a995b989a3316881d4e60a7aa1683
2026-12-02 12:41:36 UTC  CROP  P15 P15_c02.jpg scan_box=508,1850,938,1922 size=700x117
2026-12-02 12:41:37 UTC  CROP  X01 X01_c01.jpg scan_box=1287,30,1677,130 size=700x179 on=page.jpg
2026-12-02 12:43:46 UTC  APPLY  places=9 changed=7 page_sha256=d374985a3c085a3e3ddbba3e313e25e4aac47d0994f5587479bc6965eadb2653 answers_sha256=e1c455dcbd22154ebde568d05c94a72d66ea975f2324a34b5dbbeb59178b16c4 unknown_commands=0
2026-12-02 12:43:46 UTC  DONE  all conditions hold
2026-12-02 13:17:17 UTC  DONE  all conditions hold
```
