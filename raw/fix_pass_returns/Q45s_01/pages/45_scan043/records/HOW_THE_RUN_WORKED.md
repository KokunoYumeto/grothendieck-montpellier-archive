# How the run worked: Q45s_01_45_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45s_01_45_043

Page: cote 45, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:38 UTC  PLACES  places=3 pictures=7 his=0 placed_by_map=28
2026-12-02 15:43:39 UTC  CROP  P13 P13_c01.jpg scan_box=465,862,946,916 size=700x79
2026-12-02 15:43:39 UTC  CROP  P14 P14_c01.jpg scan_box=1424,869,1542,922 size=700x314
2026-12-02 15:43:40 UTC  CROP  P15 P15_c01.jpg scan_box=761,917,943,963 size=700x177
2026-12-02 15:44:01 UTC  READINGS  places=3 letters=6 seen_sha256=ce66858465c59a329a7eb989bc83b444c0fd33a22da51bf8eeb6a53f6de0ef13
2026-12-02 15:45:04 UTC  APPLY  places=3 changed=0 page_sha256=f3b96edc36824b8881ffc86483d9a78ad6f7f267bc6c9ab77848c662d3cea907 answers_sha256=ba6551211878e01464b6c7c2f89e23510f66b45773d244fc61ac174866bd7613 unknown_commands=0
2026-12-02 15:45:04 UTC  DONE  all conditions hold
```
