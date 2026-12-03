# How the run worked: Q157x2_42_157-2_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_42_157-2_208

Page: cote 157-2, scan 208. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:12 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=11
2026-12-03 15:31:05 UTC  CROP  P01 P01_c01.jpg scan_box=543,857,879,994 size=700x285
2026-12-03 15:31:05 UTC  CROP  P01 P01_c02.jpg scan_box=1332,942,1637,1066 size=700x285
2026-12-03 15:31:05 UTC  CROP  P02 P02_c01.jpg scan_box=275,1304,559,1387 size=700x205
2026-12-03 15:31:05 UTC  CROP  P07 P07_c01.jpg scan_box=254,1811,365,1896 size=700x536
2026-12-03 15:31:24 UTC  CROP  P01 P01_c03.jpg scan_box=877,109,1049,189 size=700x326
2026-12-03 15:31:59 UTC  READINGS  places=3 letters=3 seen_sha256=10af8b8382d24a2b0ad2aa209b0a5bc936dabbddb6e0857868ce0baad8878ccb
2026-12-03 15:34:10 UTC  APPLY  places=3 changed=2 page_sha256=11c29e18ef6e893cc11761026deeb58f88d689fa5e710d8914deb17b68d0fa3c answers_sha256=c160020beac1f834f7069acbfbe204d41dbb026689e42056512afd1bd5b66252 unknown_commands=0
2026-12-03 15:34:10 UTC  DONE  all conditions hold
```
