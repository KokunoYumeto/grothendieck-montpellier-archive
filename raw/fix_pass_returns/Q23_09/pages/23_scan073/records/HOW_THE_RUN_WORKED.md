# How the run worked: Q23_09_23_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_09_23_073

Page: cote 23, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:44 UTC.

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
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:28:16 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=8
2026-12-02 13:31:00 UTC  CROP  P02 P02_c01.jpg scan_box=944,423,1126,497 size=700x285
2026-12-02 13:31:00 UTC  CROP  P03 P03_c01.jpg scan_box=227,490,496,765 size=685x700
2026-12-02 13:31:00 UTC  CROP  P03 P03_c02.jpg scan_box=991,507,1189,574 size=700x237
2026-12-02 13:31:00 UTC  CROP  P03 P03_c03.jpg scan_box=808,640,1206,774 size=700x236
2026-12-02 13:31:01 UTC  CROP  P04 P04_c01.jpg scan_box=180,919,619,1327 size=700x651
2026-12-02 13:31:01 UTC  CROP  P04 P04_c02.jpg scan_box=456,1193,952,1394 size=700x284
2026-12-02 13:31:01 UTC  CROP  P06 P06_c01.jpg scan_box=1053,1488,1233,1568 size=700x311
2026-12-02 13:31:01 UTC  CROP  P07 P07_c01.jpg scan_box=906,1708,1186,1769 size=700x152
2026-12-02 13:31:02 UTC  CROP  P09 P09_c01.jpg scan_box=1026,826,1661,1214 size=700x428 on=G04
2026-12-02 13:35:02 UTC  READINGS  places=6 letters=10 seen_sha256=be542daa51f26d46ae30dccbe38eaafc711a4f70599c4866fa1a2050e9739565
2026-12-02 13:43:26 UTC  APPLY  places=6 changed=3 page_sha256=73bec3c072078a59e3ce0b56ed96475a7a76f6ff05f11b93981bd027e67ae676 answers_sha256=533437502d8bd77868d8d73942c18ba46ebc556d08c3fc4943e95367cdd29a31 unknown_commands=1
2026-12-02 13:43:26 UTC  DONE  all conditions hold
2026-12-02 13:44:44 UTC  DONE  all conditions hold
```
