# How the run worked: N34_07_34_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_07_34_080

Page: cote 34, scan 80. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:41:23 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=10
2026-12-01 17:42:10 UTC  CROP  P05 P05_c01.jpg scan_box=622,231,858,326 size=700x282
2026-12-01 17:42:11 UTC  CROP  P15 P15_c01.jpg scan_box=321,995,463,1065 size=700x345
2026-12-01 17:42:12 UTC  CROP  P15 P15_c02.jpg scan_box=571,987,685,1061 size=700x454
2026-12-01 17:42:13 UTC  CROP  P16 P16_c01.jpg scan_box=1086,980,1290,1062 size=700x281
2026-12-01 17:42:14 UTC  CROP  P23 P23_c01.jpg scan_box=811,1217,955,1300 size=700x403
2026-12-01 17:42:15 UTC  CROP  P34 P34_c01.jpg scan_box=330,1857,472,1939 size=700x404
2026-12-01 17:42:16 UTC  CROP  P34 P34_c02.jpg scan_box=563,1843,727,1936 size=700x397
2026-12-01 17:42:17 UTC  CROP  P38 P38_c01.jpg scan_box=757,2003,843,2071 size=700x553
2026-12-01 17:42:19 UTC  CROP  P39 P39_c01.jpg scan_box=143,2035,332,2118 size=700x307
2026-12-01 17:42:19 UTC  CROP  P42 P42_c01.jpg scan_box=1233,2038,1617,2133 size=700x173
2026-12-01 17:42:20 UTC  CROP  P40 P40_c01.jpg scan_box=665,2016,787,2105 size=700x511
2026-12-01 17:43:48 UTC  READINGS  places=8 letters=16 seen_sha256=94d140276489bca2c9950aabc401538a9d6a26a28024975ff20ed73c245f0335
2026-12-01 17:46:24 UTC  APPLY  places=8 changed=4 page_sha256=1fbd30f653212192ec8b6fd12d3d475fd4a0b3b185d30032d290974672758275 answers_sha256=a074d282f87b53608f7967dccdfcbf1942e50179cc12323433758d16f52be375 unknown_commands=0
2026-12-01 17:46:25 UTC  DONE  all conditions hold
2026-12-01 18:25:49 UTC  DONE  all conditions hold
```
