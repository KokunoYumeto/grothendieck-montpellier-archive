# How the run worked: Q157x4_42_157-4_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_42_157-4_210

Page: cote 157-4, scan 210. Written by tools/done.py from out/progress.log, 2026-12-03 17:25:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:22:57 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=14
2026-12-03 17:23:39 UTC  CROP  P02 P02_c01.jpg scan_box=1052,84,1289,197 size=700x334
2026-12-03 17:23:39 UTC  CROP  P04 P04_c01.jpg scan_box=1362,235,1411,292 size=602x700
2026-12-03 17:23:39 UTC  CROP  P06 P06_c01.jpg scan_box=242,490,317,573 size=633x700
2026-12-03 17:23:40 UTC  CROP  P11 P11_c01.jpg scan_box=610,986,1158,1111 size=700x160
2026-12-03 17:23:40 UTC  CROP  P13 P13_c01.jpg scan_box=668,2062,1023,2144 size=700x162
2026-12-03 17:23:41 UTC  CROP  P03 P03_c01.jpg scan_box=859,188,1496,264 size=700x84 on=G01
2026-12-03 17:23:41 UTC  CROP  P15 P15_c01.jpg scan_box=42,432,246,612 size=700x618 on=G02
2026-12-03 17:24:12 UTC  READINGS  places=5 letters=5 seen_sha256=496cc2e8003009cfadf7440a1e57f800d8dd86ad02053e11a129ae6a81d1fdfa
2026-12-03 17:25:32 UTC  APPLY  places=5 changed=4 page_sha256=64cf6f8459d923de70f270d76a19f918cd97076aee97babe334cc807c121c471 answers_sha256=eb7970a2952d91d1c507fbe56e0b046071de821b2fb54c1afee65b7fcd427aac unknown_commands=0
2026-12-03 17:25:32 UTC  DONE  all conditions hold
```
