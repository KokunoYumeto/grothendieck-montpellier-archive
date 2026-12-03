# How the run worked: Q157x5a_20_157-5_625

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_20_157-5_625

Page: cote 157-5, scan 625. Written by tools/done.py from out/progress.log, 2026-12-03 18:33:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:30:33 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=12
2026-12-03 18:31:06 UTC  CROP  P02 P02_c01.jpg scan_box=1155,76,1320,159 size=700x352
2026-12-03 18:31:07 UTC  CROP  P03 P03_c01.jpg scan_box=1188,240,1399,348 size=700x358
2026-12-03 18:31:07 UTC  CROP  P04 P04_c01.jpg scan_box=891,505,1004,594 size=700x551
2026-12-03 18:31:08 UTC  CROP  P06 P06_c01.jpg scan_box=732,1732,793,1816 size=508x700
2026-12-03 18:31:08 UTC  CROP  P07 P07_c01.jpg scan_box=826,1715,915,1798 size=700x653
2026-12-03 18:31:09 UTC  CROP  P08 P08_c01.jpg scan_box=1212,1706,1274,1786 size=542x700
2026-12-03 18:31:09 UTC  CROP  P09 P09_c01.jpg scan_box=1375,1701,1467,1788 size=700x662
2026-12-03 18:31:10 UTC  CROP  P11 P11_c01.jpg scan_box=179,2163,478,2272 size=700x255
2026-12-03 18:31:10 UTC  CROP  P12 P12_c01.jpg scan_box=465,2221,936,2322 size=700x150
2026-12-03 18:31:55 UTC  READINGS  places=9 letters=9 seen_sha256=3976ef514032ab85e8eb7e05abb02e8fe3b4bd16dbdbbf69204f0da7e8dda10e
2026-12-03 18:33:09 UTC  APPLY  places=9 changed=6 page_sha256=cfd2d852d65bd18b4a5abca94ff3afcf92d33e68c7961c889a624726fcb417e2 answers_sha256=ac9e0fe3ce822f2692118c5560018989c3b4e73fd1c2f1c1efb0fa86eb274146 unknown_commands=0
2026-12-03 18:33:09 UTC  DONE  all conditions hold
```
