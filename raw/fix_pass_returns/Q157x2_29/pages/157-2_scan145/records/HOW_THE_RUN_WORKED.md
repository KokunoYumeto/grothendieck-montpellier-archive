# How the run worked: Q157x2_29_157-2_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_29_157-2_145

Page: cote 157-2, scan 145. Written by tools/done.py from out/progress.log, 2026-12-03 16:42:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x0.88)).

## The log

```
2026-12-03 16:27:21 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=16
2026-12-03 16:28:29 UTC  CROP  P02 P02_c01.jpg scan_box=508,199,607,268 size=700x488
2026-12-03 16:28:29 UTC  CROP  P05 P05_c01.jpg scan_box=1415,361,1680,484 size=700x325
2026-12-03 16:28:30 UTC  CROP  P06 P06_c01.jpg scan_box=718,606,973,673 size=700x184
2026-12-03 16:28:30 UTC  CROP  P08 P08_c01.jpg scan_box=1415,599,1664,715 size=700x326
2026-12-03 16:28:30 UTC  CROP  P09 P09_c01.jpg scan_box=546,770,1033,1289 size=657x700 on=page.jpg
2026-12-03 16:28:30 UTC  CROP  P09 P09_c02.jpg scan_box=554,806,665,903 size=700x612
2026-12-03 16:28:30 UTC  CROP  P15 P15_c01.jpg scan_box=896,1873,1044,1984 size=700x525
2026-12-03 16:28:30 UTC  CROP  P17 P17_c01.jpg scan_box=1120,746,1675,1006 size=700x328 on=page.jpg
2026-12-03 16:28:31 UTC  CROP  P17 P17_c02.jpg scan_box=1116,977,1675,1102 size=700x157 on=page.jpg
2026-12-03 16:28:31 UTC  CROP  P17 P17_c03.jpg scan_box=1120,1077,1675,1245 size=700x212 on=page.jpg
2026-12-03 16:29:22 UTC  CROP  P17 P17_c04.jpg scan_box=1523,938,1683,1106 size=667x700 on=page.jpg
2026-12-03 16:30:12 UTC  READINGS  places=8 letters=8 seen_sha256=4d624925888cb45c1e56d4171e1847f15243ebc6524e028795dbe0bd1bdd8129
2026-12-03 16:31:18 UTC  CROP  X01 X01_c01.jpg scan_box=502,2131,612,2212 size=700x515 on=G05
2026-12-03 16:32:01 UTC  APPLY  places=8 changed=9 page_sha256=4b35968ba8a6d8c64ac135e3e0a0a9babb7d7d76d8a6b13e7fe479b7648e46a0 answers_sha256=a58d9733bfbedb551037febf0fec9f3642239423616b36540842a7c4dc51f011 unknown_commands=0
2026-12-03 16:32:01 UTC  DONE  all conditions hold
2026-12-03 16:42:17 UTC  DONE  all conditions hold
```
