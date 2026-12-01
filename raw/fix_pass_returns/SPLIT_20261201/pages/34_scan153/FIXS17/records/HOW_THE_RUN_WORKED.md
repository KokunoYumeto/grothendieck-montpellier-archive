# How the run worked: FIXS17_34_153

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_153

Page: cote 34, scan 153. Written by tools/done.py from out/progress.log, 2026-12-01 15:17:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:16:30 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=5
2026-12-01 15:16:51 UTC  CROP  P04 P04_c01.jpg scan_box=515,285,610,376 size=700x671
2026-12-01 15:16:51 UTC  CROP  P05 P05_c01.jpg scan_box=359,386,621,453 size=700x179
2026-12-01 15:16:51 UTC  CROP  P05 P05_c02.jpg scan_box=645,390,937,450 size=700x144
2026-12-01 15:16:51 UTC  CROP  P09 P09_c01.jpg scan_box=974,745,1106,835 size=700x477
2026-12-01 15:16:51 UTC  CROP  P11 P11_c01.jpg scan_box=541,1046,653,1115 size=700x431
2026-12-01 15:16:51 UTC  CROP  P13 P13_c01.jpg scan_box=568,1458,914,1541 size=700x168
2026-12-01 15:17:13 UTC  READINGS  places=5 letters=10 seen_sha256=e157db88668fc0c2099c360a80878552dfa40796b361656a41875929d47c0349
2026-12-01 15:17:36 UTC  APPLY  places=5 changed=2 page_sha256=3454b4d86366f7a095cbf5308c293078758df1ad805c03052cebe133d27b7bff answers_sha256=1d3fb85a5d978bb07583bb49efe8efd9ebea79f0871ee04634730ea425491f80 unknown_commands=0
2026-12-01 15:17:38 UTC  DONE  all conditions hold
```
