# How the run worked: Q83_01_83_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_01_83_188

Page: cote 83, scan 188. Written by tools/done.py from out/progress.log, 2026-12-02 19:40:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:37:48 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=6
2026-12-02 19:38:28 UTC  CROP  P02 P02_c01.jpg scan_box=418,887,596,951 size=700x252
2026-12-02 19:38:29 UTC  CROP  P03 P03_c01.jpg scan_box=941,926,1216,1026 size=700x255
2026-12-02 19:38:30 UTC  CROP  P09 P09_c01.jpg scan_box=1485,1725,1606,1800 size=700x434 on=G04
2026-12-02 19:38:31 UTC  CROP  P07 P07_c01.jpg scan_box=7,2191,159,2351 size=665x700 on=page.jpg
2026-12-02 19:39:21 UTC  CROP  X01 X01_c01.jpg scan_box=538,697,1208,825 size=700x134 on=page.jpg
2026-12-02 19:39:22 UTC  CROP  P09 P09_c02.jpg scan_box=223,1848,482,1972 size=700x335 on=page.jpg
2026-12-02 19:39:23 UTC  READINGS  places=4 letters=7 seen_sha256=c50143129fc818b0ccaceae301bd875eb132872e6e4bd3d9197925319bf222e3
2026-12-02 19:40:51 UTC  APPLY  places=4 changed=2 page_sha256=f1ea014d4144d4c1dd718990b48e6fd270b135bbad59e12728534c703ee33269 answers_sha256=1dcb940132373a55bef1e4317ec194f241ec97d7b9471531c6943d8a824366b5 unknown_commands=0
2026-12-02 19:40:51 UTC  DONE  all conditions hold
```
