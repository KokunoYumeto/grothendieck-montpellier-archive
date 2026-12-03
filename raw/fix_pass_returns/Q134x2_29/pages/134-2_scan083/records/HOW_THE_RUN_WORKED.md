# How the run worked: Q134x2_29_134-2_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_29_134-2_083

Page: cote 134-2, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 14:54:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:07 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=0
2026-12-03 14:53:54 UTC  CROP  P01 P01_c01.jpg scan_box=1172,55,1307,182 size=700x659 on=page.jpg
2026-12-03 14:54:01 UTC  READINGS  places=1 letters=1 seen_sha256=940b2c0db6247eac1c6b13221de0f154e12a64e331f2dce3d32216d59373cfd1
2026-12-03 14:54:29 UTC  APPLY  places=1 changed=1 page_sha256=e9124194966d63463ffab2560f4d3c19ad346a07595ad7ce6a1f6700bbffc100 answers_sha256=f344a77b0d788dba52a3a3502a3519d02bd661864786301e844cd2f31e0c03c8 unknown_commands=0
2026-12-03 14:54:29 UTC  DONE  all conditions hold
```
