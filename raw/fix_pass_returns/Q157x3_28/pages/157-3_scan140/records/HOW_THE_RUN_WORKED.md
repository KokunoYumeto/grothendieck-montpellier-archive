# How the run worked: Q157x3_28_157-3_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_28_157-3_140

Page: cote 157-3, scan 140. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:42:58 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=17
2026-12-03 20:43:07 UTC  CROP  P01 P01_c01.jpg scan_box=351,167,453,247 size=700x549
2026-12-03 20:43:07 UTC  CROP  P02 P02_c01.jpg scan_box=1199,175,1334,258 size=700x430
2026-12-03 20:43:07 UTC  CROP  P03 P03_c01.jpg scan_box=1025,260,1291,383 size=700x324
2026-12-03 20:43:07 UTC  CROP  P05 P05_c01.jpg scan_box=267,460,811,604 size=700x185
2026-12-03 20:43:07 UTC  CROP  P05 P05_c02.jpg scan_box=836,436,1376,565 size=700x167
2026-12-03 20:43:07 UTC  CROP  P07 P07_c01.jpg scan_box=422,658,1045,812 size=700x173
2026-12-03 20:43:07 UTC  CROP  P07 P07_c02.jpg scan_box=1080,650,1407,818 size=700x360
2026-12-03 20:43:07 UTC  CROP  P08 P08_c01.jpg scan_box=864,908,1074,996 size=700x293
2026-12-03 20:43:07 UTC  CROP  P17 P17_c01.jpg scan_box=1401,2119,1614,2206 size=700x286 on=G04
2026-12-03 20:43:19 UTC  READINGS  places=6 letters=6 seen_sha256=595fe60a1bf6292b683b02f983e476eb0af5f07ede3ddde6eab30dd99ad626ae
2026-12-03 20:43:42 UTC  APPLY  places=6 changed=4 page_sha256=17891a2d558160fe1ea7a23d85c24f42975721e83e81ef9190b41aa07e00d75a answers_sha256=182bd4a7b1ad6393652938ccb5600ce46a6683e814477d267635130bc24084fa unknown_commands=0
2026-12-03 20:43:42 UTC  DONE  all conditions hold
2026-12-03 20:44:38 UTC  DONE  all conditions hold
```
