# How the run worked: Q80_11_80_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_11_80_066

Page: cote 80, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 12:38:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 9 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:19 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=25
2026-12-02 12:25:35 UTC  CROP  P01 P01_c01.jpg scan_box=378,24,551,132 size=700x437
2026-12-02 12:25:35 UTC  CROP  P02 P02_c01.jpg scan_box=931,84,1125,148 size=700x231
2026-12-02 12:25:36 UTC  CROP  P03 P03_c01.jpg scan_box=1423,88,1624,162 size=700x258
2026-12-02 12:25:36 UTC  CROP  P04 P04_c01.jpg scan_box=296,171,510,247 size=700x249
2026-12-02 12:25:36 UTC  CROP  P05 P05_c01.jpg scan_box=588,161,922,251 size=700x189
2026-12-02 12:25:37 UTC  CROP  P07 P07_c01.jpg scan_box=419,471,748,600 size=700x274
2026-12-02 12:25:37 UTC  CROP  P08 P08_c01.jpg scan_box=1299,562,1519,674 size=700x356
2026-12-02 12:25:37 UTC  CROP  P09 P09_c01.jpg scan_box=1153,680,1473,771 size=700x199
2026-12-02 12:25:37 UTC  CROP  P11 P11_c01.jpg scan_box=612,899,883,997 size=700x253
2026-12-02 12:25:37 UTC  CROP  P13 P13_c01.jpg scan_box=1124,1068,1341,1188 size=700x387
2026-12-02 12:25:38 UTC  CROP  P15 P15_c01.jpg scan_box=666,1419,831,1528 size=700x462
2026-12-02 12:25:39 UTC  CROP  P17 P17_c01.jpg scan_box=612,1647,698,1728 size=700x659
2026-12-02 12:25:39 UTC  CROP  P22 P22_c01.jpg scan_box=771,2013,880,2098 size=700x546
2026-12-02 12:25:39 UTC  CROP  P24 P24_c01.jpg scan_box=254,2105,604,2187 size=700x164
2026-12-02 12:25:39 UTC  CROP  P25 P25_c01.jpg scan_box=760,2109,1095,2191 size=700x171
2026-12-02 12:25:40 UTC  CROP  P25 P25_c02.jpg scan_box=844,2175,1218,2298 size=700x230
2026-12-02 12:25:40 UTC  CROP  P25 P25_c03.jpg scan_box=1132,2101,1277,2185 size=700x406
2026-12-02 12:26:53 UTC  READINGS  places=15 letters=30 seen_sha256=03d066242dc9c9214292d1e9540e1739089721a1b4501e93368829b6c91008e1
2026-12-02 12:29:10 UTC  APPLY  places=15 changed=7 page_sha256=cfe1ab10a8edbd7f1d5e8487cd567a8b13c1537bd93ee236a674117a321133b0 answers_sha256=58d40f55222d9b6a5838b37a203c00b140516dc4dbdbf0f46a755cbae576572a unknown_commands=0
2026-12-02 12:29:10 UTC  DONE  all conditions hold
2026-12-02 12:38:16 UTC  DONE  all conditions hold
```
