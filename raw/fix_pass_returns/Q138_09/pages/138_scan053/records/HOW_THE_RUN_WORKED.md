# How the run worked: Q138_09_138_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_09_138_053

Page: cote 138, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 13:52:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P06 (none (G03 x1.00)).

## The log

```
2026-12-02 13:34:06 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=6
2026-12-02 13:35:34 UTC  CROP  P02 P02_c01.jpg scan_box=825,57,1149,121 size=700x138
2026-12-02 13:35:34 UTC  CROP  P03 P03_c01.jpg scan_box=825,124,1097,193 size=700x178
2026-12-02 13:35:34 UTC  CROP  P04 P04_c01.jpg scan_box=390,182,736,311 size=700x261 on=G01
2026-12-02 13:35:34 UTC  CROP  P04 P04_c02.jpg scan_box=288,273,761,466 size=700x286
2026-12-02 13:35:34 UTC  CROP  P04 P04_c03.jpg scan_box=116,447,615,677 size=700x323
2026-12-02 13:35:34 UTC  CROP  P04 P04_c04.jpg scan_box=783,434,1151,546 size=700x213
2026-12-02 13:35:34 UTC  CROP  P05 P05_c01.jpg scan_box=339,621,669,701 size=700x170
2026-12-02 13:35:34 UTC  CROP  P08 P08_c01.jpg scan_box=782,580,1186,830 size=700x433 on=page.jpg
2026-12-02 13:37:09 UTC  CROP  P04 P04_c05.jpg scan_box=10,453,320,802 size=622x700
2026-12-02 13:37:09 UTC  CROP  P03 P03_c02.jpg scan_box=942,134,1000,166 size=700x386 on=G01
2026-12-02 13:38:03 UTC  READINGS  places=6 letters=11 seen_sha256=f3d14f8d734be384cd29101252ee2b58489dc3f045f01952d97d90bf62332898
2026-12-02 13:40:27 UTC  APPLY  places=6 changed=4 page_sha256=15b76e32fe20503181487bb3ff7cf0757a45445b24bd9a0b51d16f925a0c5b82 answers_sha256=7b90cc23daeb3c62be2cb667bcd71b88124f94c48045d5ef0ef5ad590c33ad46 unknown_commands=0
2026-12-02 13:40:27 UTC  DONE  all conditions hold
2026-12-02 13:52:32 UTC  DONE  all conditions hold
```
