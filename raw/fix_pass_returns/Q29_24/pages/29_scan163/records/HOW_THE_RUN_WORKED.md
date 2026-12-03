# How the run worked: Q29_24_29_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_24_29_163

Page: cote 29, scan 163. Written by tools/done.py from out/progress.log, 2026-12-03 12:38:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:35:23 UTC  PLACES  places=4 pictures=1 his=1 placed_by_map=5
2026-12-03 12:35:47 UTC  CROP  P01 P01_c01.jpg scan_box=510,94,730,173 size=700x251
2026-12-03 12:35:47 UTC  CROP  P02 P02_c01.jpg scan_box=1228,93,1309,192 size=573x700
2026-12-03 12:35:48 UTC  CROP  P02 P02_c02.jpg scan_box=1302,105,1435,180 size=700x395
2026-12-03 12:35:48 UTC  CROP  P04 P04_c01.jpg scan_box=794,165,1175,261 size=700x176
2026-12-03 12:35:48 UTC  CROP  P05 P05_c01.jpg scan_box=1214,100,1582,321 size=700x420 on=page.jpg
2026-12-03 12:35:48 UTC  CROP  P05 P05_c02.jpg scan_box=1400,139,1536,279 size=680x700 on=page.jpg
2026-12-03 12:36:25 UTC  READINGS  places=4 letters=8 seen_sha256=05e08e243305365454dcb300754e524b1ebcf741c24440a2abb3f1aa989df671
2026-12-03 12:36:39 UTC  CROP  P04 P04_c02.jpg scan_box=794,165,973,251 size=700x336
2026-12-03 12:38:26 UTC  APPLY  places=4 changed=2 page_sha256=acbca7b1262bca09f69fece9c27ca14056d13784899f6075c400b2e664c8d8b8 answers_sha256=6a90fa394f5e92af029e17914ca7de236b04742d658c2206ea78c60860c3ecf0 unknown_commands=0
2026-12-03 12:38:26 UTC  DONE  all conditions hold
```
