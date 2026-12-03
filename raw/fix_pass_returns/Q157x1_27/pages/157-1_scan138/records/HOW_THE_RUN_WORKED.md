# How the run worked: Q157x1_27_157-1_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_27_157-1_138

Page: cote 157-1, scan 138. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:46:23 UTC  PLACES  places=2 pictures=6 his=0 placed_by_map=11
2026-12-03 20:46:32 UTC  CROP  P11 P11_c01.jpg scan_box=1237,2112,1428,2211 size=700x363
2026-12-03 20:46:32 UTC  CROP  P12 P12_c01.jpg scan_box=155,2116,312,2194 size=700x348 on=G06
2026-12-03 20:46:32 UTC  CROP  P07 P07_c01.jpg scan_box=242,1757,476,1821 size=700x191
2026-12-03 20:46:38 UTC  READINGS  places=2 letters=2 seen_sha256=afae8830d6ec22469e42d6bf13c7088e2864565320cea52d81db022e678452ae
2026-12-03 20:46:47 UTC  CROP  X01 X01_c01.jpg scan_box=243,587,784,663 size=700x98 on=page.jpg
2026-12-03 20:47:09 UTC  APPLY  places=2 changed=1 page_sha256=643567e5436fd423233b77ea59fb013cba5a082e878cb8e26c6c280f0afb7307 answers_sha256=37649657e4144f74798f1e4543811a10ca385af98ccb589b133353b297b06191 unknown_commands=0
2026-12-03 20:47:09 UTC  DONE  all conditions hold
2026-12-03 20:47:31 UTC  DONE  all conditions hold
```
