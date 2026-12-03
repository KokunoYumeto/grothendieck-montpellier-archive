# How the run worked: Q157x4_41_157-4_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_41_157-4_205

Page: cote 157-4, scan 205. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:26 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=23
2026-12-03 20:41:33 UTC  CROP  P05 P05_c01.jpg scan_box=595,449,746,556 size=700x496
2026-12-03 20:41:33 UTC  CROP  P05 P05_c02.jpg scan_box=745,422,1041,533 size=700x262
2026-12-03 20:41:34 UTC  CROP  P06 P06_c01.jpg scan_box=1356,351,1487,468 size=700x625
2026-12-03 20:41:34 UTC  CROP  P07 P07_c01.jpg scan_box=404,541,504,635 size=700x658
2026-12-03 20:41:34 UTC  CROP  P10 P10_c01.jpg scan_box=1052,696,1385,820 size=700x261 on=G01
2026-12-03 20:41:34 UTC  CROP  P17 P17_c01.jpg scan_box=1218,1420,1480,1525 size=700x281
2026-12-03 20:41:34 UTC  CROP  X01 X01_c01.jpg scan_box=1086,547,1534,658 size=700x173 on=G01
2026-12-03 20:41:34 UTC  CROP  X02 X02_c01.jpg scan_box=982,2130,1533,2229 size=700x126 on=G03
2026-12-03 20:41:43 UTC  READINGS  places=5 letters=5 seen_sha256=b0abe0d0eadf5b753fff3416e4d389160a8bb5441977422f7687f5d49e3b80ee
2026-12-03 20:42:03 UTC  APPLY  places=5 changed=4 page_sha256=f5a6df9d142cc92f44b5ab32947aa54ef5d276669c7ffdc69fa1df9a37a020d5 answers_sha256=76c000c988b077c8fb39ea6545d1d6e9a9203b084de1e6f146281b87dcb32031 unknown_commands=0
2026-12-03 20:42:03 UTC  DONE  all conditions hold
2026-12-03 20:45:39 UTC  DONE  all conditions hold
```
