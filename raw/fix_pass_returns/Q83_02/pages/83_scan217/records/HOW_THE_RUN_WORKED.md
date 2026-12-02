# How the run worked: Q83_02_83_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_02_83_217

Page: cote 83, scan 217. Written by tools/done.py from out/progress.log, 2026-12-02 13:50:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:39:46 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=7
2026-12-02 13:40:28 UTC  CROP  P01 P01_c01.jpg scan_box=464,62,891,175 size=700x185
2026-12-02 13:40:28 UTC  CROP  P01 P01_c02.jpg scan_box=461,197,657,289 size=700x329
2026-12-02 13:40:29 UTC  CROP  P02 P02_c01.jpg scan_box=741,503,915,620 size=700x471
2026-12-02 13:40:29 UTC  CROP  P02 P02_c02.jpg scan_box=529,771,947,892 size=700x203
2026-12-02 13:40:29 UTC  CROP  P03 P03_c01.jpg scan_box=100,1014,453,1119 size=700x208 on=G03
2026-12-02 13:40:29 UTC  CROP  P05 P05_c01.jpg scan_box=170,1122,388,1224 size=700x328
2026-12-02 13:40:29 UTC  CROP  P07 P07_c01.jpg scan_box=901,1062,1302,1178 size=700x202
2026-12-02 13:40:29 UTC  CROP  P07 P07_c02.jpg scan_box=910,1308,1275,1443 size=700x259
2026-12-02 13:40:30 UTC  CROP  P07 P07_c03.jpg scan_box=1635,1371,2236,1591 size=700x256
2026-12-02 13:42:29 UTC  READINGS  places=5 letters=10 seen_sha256=9f0345871c59f1be8db530ddadf0d0b12aa04fb3498b7642d657199b5edb97d5
2026-12-02 13:47:55 UTC  APPLY  places=5 changed=5 page_sha256=63297ec1bb6b7cf5920dcd8954bd0b72c50a197ef77da3f02d582f087f56eecd answers_sha256=bc60666735f8ad607227bea59d8db97acb9c4585a42758e6e745af93f0f8a2da unknown_commands=0
2026-12-02 13:47:56 UTC  DONE  all conditions hold
2026-12-02 13:50:47 UTC  DONE  all conditions hold
```
