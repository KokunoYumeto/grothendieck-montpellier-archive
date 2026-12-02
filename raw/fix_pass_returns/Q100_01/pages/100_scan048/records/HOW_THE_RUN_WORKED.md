# How the run worked: Q100_01_100_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_01_100_048

Page: cote 100, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:14 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=32
2026-12-02 12:44:17 UTC  CROP  P02 P02_c01.jpg scan_box=608,321,703,400 size=700x582
2026-12-02 12:44:17 UTC  CROP  P04 P04_c01.jpg scan_box=1194,418,1262,504 size=553x700
2026-12-02 12:44:17 UTC  CROP  P06 P06_c01.jpg scan_box=1177,495,1283,571 size=700x502
2026-12-02 12:44:17 UTC  CROP  P05 P05_c01.jpg scan_box=1461,435,1598,483 size=700x245
2026-12-02 12:44:17 UTC  CROP  P10 P10_c01.jpg scan_box=346,784,431,843 size=700x486
2026-12-02 12:44:18 UTC  CROP  P18 P18_c01.jpg scan_box=990,1138,1151,1215 size=700x335
2026-12-02 12:44:18 UTC  CROP  P18 P18_c02.jpg scan_box=981,1211,1345,1269 size=700x112
2026-12-02 12:44:18 UTC  CROP  P26 P26_c01.jpg scan_box=851,1583,993,1642 size=700x291
2026-12-02 12:44:18 UTC  CROP  P27 P27_c01.jpg scan_box=958,1530,1111,1637 size=700x490
2026-12-02 12:44:18 UTC  CROP  P29 P29_c01.jpg scan_box=1072,1645,1164,1730 size=700x647
2026-12-02 12:44:19 UTC  CROP  P29 P29_c02.jpg scan_box=1192,1642,1411,1731 size=700x284
2026-12-02 12:44:19 UTC  CROP  P31 P31_c01.jpg scan_box=798,1784,908,1845 size=700x388
2026-12-02 12:44:19 UTC  CROP  P31 P31_c02.jpg scan_box=999,1783,1091,1847 size=700x487
2026-12-02 12:44:19 UTC  CROP  P32 P32_c01.jpg scan_box=606,1951,716,2008 size=700x363
2026-12-02 12:44:19 UTC  CROP  P32 P32_c02.jpg scan_box=767,1951,899,2024 size=700x387
2026-12-02 12:45:06 UTC  READINGS  places=13 letters=26 seen_sha256=011dd999bbc0a7c31ef784b6d840e900fed46b0e11b43db331d5ba1085893fcb
2026-12-02 12:46:29 UTC  APPLY  places=13 changed=1 page_sha256=b180994d0edf785e0d46cb6b3d6206b0ade3eb018451bc2a5c1b0355123c5f3a answers_sha256=1f7de25d4ca760a277e59c794d3575ed95933a68d01879c4f5c4c1c9d640f073 unknown_commands=0
2026-12-02 12:46:29 UTC  DONE  all conditions hold
2026-12-02 13:18:10 UTC  APPLY  places=13 changed=1 page_sha256=b180994d0edf785e0d46cb6b3d6206b0ade3eb018451bc2a5c1b0355123c5f3a answers_sha256=3ae0dce931d860f7d944ca3ddacab0f74fad4b1f470a9bc515a7f936abfc7d28 unknown_commands=0
2026-12-02 13:18:10 UTC  DONE  all conditions hold
2026-12-02 13:18:41 UTC  DONE  all conditions hold
```
