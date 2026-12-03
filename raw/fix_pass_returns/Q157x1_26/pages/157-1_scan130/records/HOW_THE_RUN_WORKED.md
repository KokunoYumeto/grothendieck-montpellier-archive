# How the run worked: Q157x1_26_157-1_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_26_157-1_130

Page: cote 157-1, scan 130. Written by tools/done.py from out/progress.log, 2026-12-03 15:01:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:36 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=4
2026-12-03 14:58:32 UTC  CROP  P01 P01_c01.jpg scan_box=279,40,325,112 size=447x700
2026-12-03 14:58:33 UTC  CROP  P02 P02_c01.jpg scan_box=314,36,371,103 size=596x700
2026-12-03 14:58:33 UTC  CROP  P03 P03_c01.jpg scan_box=650,131,802,195 size=700x295 on=page.jpg
2026-12-03 14:58:33 UTC  CROP  P04 P04_c01.jpg scan_box=1000,280,1124,354 size=700x418
2026-12-03 14:58:58 UTC  READINGS  places=4 letters=4 seen_sha256=1e044b5d8ac993c8964941148d83ee7324454232711749eeb749831a5d149359
2026-12-03 15:00:08 UTC  CROP  X01 X01_c01.jpg scan_box=1296,280,1355,319 size=700x463 on=G02
2026-12-03 15:00:08 UTC  CROP  X02 X02_c01.jpg scan_box=1013,39,1066,99 size=618x700 on=G01
2026-12-03 15:01:30 UTC  APPLY  places=4 changed=5 page_sha256=5e9c2687a2b623c1a487603ba891107520ef3ac85e873a5e502b1239591a3467 answers_sha256=55f538f6f9c8e637be7a9dab4a3bbc48cd34e2baa779a59d2dde465d335b29f4 unknown_commands=0
2026-12-03 15:01:31 UTC  DONE  all conditions hold
```
