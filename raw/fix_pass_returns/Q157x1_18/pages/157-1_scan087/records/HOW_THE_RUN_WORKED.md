# How the run worked: Q157x1_18_157-1_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_18_157-1_087

Page: cote 157-1, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:32:26 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-03 18:33:02 UTC  CROP  P01 P01_c01.jpg scan_box=1096,266,1175,336 size=700x620
2026-12-03 18:33:02 UTC  CROP  P02 P02_c01.jpg scan_box=728,339,1211,481 size=700x206
2026-12-03 18:33:02 UTC  CROP  P05 P05_c01.jpg scan_box=1050,488,1253,575 size=700x300
2026-12-03 18:33:02 UTC  CROP  P06 P06_c01.jpg scan_box=685,822,989,928 size=700x244
2026-12-03 18:33:02 UTC  CROP  P06 P06_c02.jpg scan_box=1001,804,1411,909 size=700x179
2026-12-03 18:33:03 UTC  CROP  P07 P07_c01.jpg scan_box=359,1031,643,1152 size=700x298
2026-12-03 18:33:03 UTC  CROP  P08 P08_c01.jpg scan_box=258,1420,446,1503 size=700x309
2026-12-03 18:33:03 UTC  CROP  P12 P12_c01.jpg scan_box=1207,2260,1445,2358 size=700x288
2026-12-03 18:34:14 UTC  READINGS  places=7 letters=7 seen_sha256=a89d8c27fa4b59049eb3f54fd8f67742249bcffe48569a393a59558becd1e9b6
2026-12-03 18:35:00 UTC  CROP  P05 P05_c02.jpg scan_box=828,519,935,594 size=700x491
2026-12-03 18:35:00 UTC  CROP  X01 X01_c01.jpg scan_box=748,1275,859,1333 size=700x366 on=G02
2026-12-03 18:35:00 UTC  CROP  X02 X02_c01.jpg scan_box=922,2215,1027,2272 size=700x380 on=G04
2026-12-03 18:35:00 UTC  CROP  X03 X03_c01.jpg scan_box=677,1726,791,1811 size=700x522 on=G03
2026-12-03 18:35:00 UTC  CROP  X04 X04_c01.jpg scan_box=408,2026,507,2099 size=700x516 on=G04
2026-12-03 18:36:52 UTC  APPLY  places=7 changed=9 page_sha256=715dd4ff8ed02371f86435a132ee75b287395113409a4c8f606c65db1a1f679e answers_sha256=b551f9b0e8f0d5e0bd94bdf2a86806ab6114dc6837e55584cd70bcae289f329b unknown_commands=0
2026-12-03 18:36:53 UTC  DONE  all conditions hold
```
