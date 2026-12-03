# How the run worked: Q45_05_45_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_05_45_025

Page: cote 45, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:10 UTC.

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
| a letter | 1 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:01 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=3
2026-12-03 15:27:52 UTC  CROP  P01 P01_c01.jpg scan_box=549,21,998,103 size=700x128
2026-12-03 15:27:52 UTC  CROP  P02 P02_c01.jpg scan_box=728,592,1207,697 size=700x153
2026-12-03 15:27:53 UTC  CROP  P03 P03_c01.jpg scan_box=1309,1232,1666,1318 size=700x169
2026-12-03 15:27:53 UTC  CROP  P04 P04_c01.jpg scan_box=19,2052,149,2144 size=700x495 on=page
2026-12-03 15:29:34 UTC  READINGS  places=4 letters=7 seen_sha256=51f95163aaa8644584b882073b494fa07771f513b0cbf9d1e330faa6dcadcfa1
2026-12-03 15:30:27 UTC  CROP  P04 P04_c02.jpg scan_box=507,16,1021,122 size=700x144 on=G01
2026-12-03 15:30:27 UTC  CROP  P02 P02_c02.jpg scan_box=1109,198,1360,273 size=700x209 on=G02
2026-12-03 15:32:10 UTC  APPLY  places=4 changed=3 page_sha256=6a709615551419e8294c516f50326d68253ada26d33a67f59816cd5e65be9808 answers_sha256=e87bf15d68c4b2dbf5848602cd99d8fa6f2394178c30a9d1d2666220cd61a865 unknown_commands=0
2026-12-03 15:32:10 UTC  DONE  all conditions hold
```
