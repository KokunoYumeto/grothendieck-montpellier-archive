# How the run worked: Q157x3_44_157-3_220

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_44_157-3_220

Page: cote 157-3, scan 220. Written by tools/done.py from out/progress.log, 2026-12-03 18:39:19 UTC.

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
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:35:19 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=5
2026-12-03 18:36:08 UTC  CROP  P01 P01_c01.jpg scan_box=1068,102,1257,188 size=700x319
2026-12-03 18:36:08 UTC  CROP  P04 P04_c01.jpg scan_box=456,399,767,497 size=700x221
2026-12-03 18:36:08 UTC  CROP  P05 P05_c01.jpg scan_box=885,1538,1141,2208 size=267x700 on=page.jpg
2026-12-03 18:36:08 UTC  CROP  P05 P05_c02.jpg scan_box=869,988,1173,1602 size=347x700 on=page.jpg
2026-12-03 18:37:07 UTC  CROP  P05 P05_c03.jpg scan_box=849,251,1117,924 size=279x700 on=page.jpg
2026-12-03 18:37:40 UTC  READINGS  places=3 letters=3 seen_sha256=efea1a053659e023e1dd8d24030dc23bde9ac0223aa924f745af04695bd3c29b
2026-12-03 18:39:19 UTC  APPLY  places=3 changed=2 page_sha256=609cc4c766e523691c96edd1bdeaf388fb200ebffe1715638b7be231d15f4a03 answers_sha256=462d11365770f1aa42f9009f41a2a1334e2307c9ef4afb490096d1ca64d01979 unknown_commands=0
2026-12-03 18:39:19 UTC  DONE  all conditions hold
```
