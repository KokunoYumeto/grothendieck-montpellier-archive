# How the run worked: Q157x2_75_157-2_375

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_75_157-2_375

Page: cote 157-2, scan 375. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:17 UTC.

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
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:38 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=19
2026-12-03 15:55:43 UTC  CROP  P01 P01_c01.jpg scan_box=720,11,964,187 size=700x505 on=page.jpg
2026-12-03 15:55:43 UTC  CROP  P02 P02_c01.jpg scan_box=645,175,817,390 size=560x700 on=page.jpg
2026-12-03 15:55:43 UTC  CROP  P02 P02_c02.jpg scan_box=933,839,1352,1077 size=700x398
2026-12-03 15:55:43 UTC  CROP  P10 P10_c01.jpg scan_box=305,1900,635,1992 size=700x195
2026-12-03 15:55:44 UTC  CROP  P12 P12_c01.jpg scan_box=309,1985,496,2078 size=700x348
2026-12-03 15:55:44 UTC  CROP  P17 P17_c01.jpg scan_box=1309,2175,1646,2272 size=700x201
2026-12-03 15:55:44 UTC  CROP  X01 X01_c01.jpg scan_box=421,2281,560,2347 size=700x332 on=G03
2026-12-03 15:56:54 UTC  READINGS  places=5 letters=5 seen_sha256=f5b97c7486e38dbf570c569d5c6d6b41daba4fb72fbafd69c4b8e4788b1e62ca
2026-12-03 15:58:17 UTC  APPLY  places=5 changed=6 page_sha256=24bbd23f43c038844ab3c7321bdc711ea0b2e0e6d60e7ce9228bd5a8c54b7918 answers_sha256=3ab6b5ca3ec9740969032ee4a59f2a3f12fe844fd13b38293f1d810a7309eeb1 unknown_commands=0
2026-12-03 15:58:17 UTC  DONE  all conditions hold
```
