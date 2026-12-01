# How the run worked: FIXS17_34_146

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_146

Page: cote 34, scan 146. Written by tools/done.py from out/progress.log, 2026-12-01 15:09:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:08:14 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-01 15:08:26 UTC  CROP  P01 P01_c01.jpg scan_box=689,37,968,101 size=700x161
2026-12-01 15:08:26 UTC  CROP  P02 P02_c01.jpg scan_box=1473,50,1604,105 size=700x294
2026-12-01 15:08:26 UTC  CROP  P04 P04_c01.jpg scan_box=831,124,1248,190 size=700x111
2026-12-01 15:08:26 UTC  CROP  P04 P04_c02.jpg scan_box=1226,143,1668,202 size=700x93
2026-12-01 15:08:26 UTC  CROP  P04 P04_c03.jpg scan_box=929,88,1228,150 size=700x145
2026-12-01 15:08:26 UTC  CROP  P04 P04_c04.jpg scan_box=254,228,635,282 size=700x99
2026-12-01 15:08:26 UTC  CROP  P04 P04_c05.jpg scan_box=613,229,1009,279 size=700x88
2026-12-01 15:08:26 UTC  CROP  P07 P07_c01.jpg scan_box=658,279,826,335 size=700x233
2026-12-01 15:08:26 UTC  CROP  P14 P14_c01.jpg scan_box=536,950,673,997 size=700x240
2026-12-01 15:08:26 UTC  CROP  P19 P19_c01.jpg scan_box=477,1491,681,1552 size=700x209
2026-12-01 15:08:26 UTC  CROP  P24 P24_c01.jpg scan_box=959,2033,1385,2111 size=700x128
2026-12-01 15:08:49 UTC  READINGS  places=7 letters=14 seen_sha256=a5e784dc4e807a6df44f27bf0f563b81c1cfe06054a5f672dd764cf800cfc7a6
2026-12-01 15:09:21 UTC  APPLY  places=7 changed=3 page_sha256=6780b64117d7bb3636c36f1ee0363b623ebceab66d5ab347c7a11f6495adbe34 answers_sha256=300f2274402c8509fbe05ff43662ba85045ccdf420af9079af1e52d34b0f0349 unknown_commands=0
2026-12-01 15:09:22 UTC  DONE  all conditions hold
```
