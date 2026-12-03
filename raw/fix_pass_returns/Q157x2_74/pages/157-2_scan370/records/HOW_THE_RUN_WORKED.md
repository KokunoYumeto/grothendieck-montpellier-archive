# How the run worked: Q157x2_74_157-2_370

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_74_157-2_370

Page: cote 157-2, scan 370. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:23 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=15
2026-12-03 15:54:15 UTC  CROP  P02 P02_c01.jpg scan_box=703,261,810,351 size=700x589
2026-12-03 15:54:16 UTC  CROP  P03 P03_c01.jpg scan_box=275,488,363,579 size=677x700
2026-12-03 15:54:16 UTC  CROP  P04 P04_c01.jpg scan_box=556,564,707,684 size=700x556
2026-12-03 15:54:16 UTC  CROP  P06 P06_c01.jpg scan_box=1029,637,1262,767 size=700x391
2026-12-03 15:54:16 UTC  CROP  P08 P08_c01.jpg scan_box=1444,926,1659,1047 size=700x394
2026-12-03 15:54:17 UTC  CROP  P13 P13_c01.jpg scan_box=972,1711,1214,1820 size=700x315
2026-12-03 15:54:17 UTC  CROP  P13 P13_c02.jpg scan_box=1182,1706,1345,1825 size=700x511
2026-12-03 15:55:36 UTC  READINGS  places=6 letters=6 seen_sha256=ebea56b3f222966fc102a01d42bcb9b4dadea72ff00fb4fba337475268289a7e
2026-12-03 15:56:51 UTC  CROP  X01 X01_c01.jpg scan_box=1230,1903,1446,2028 size=700x405 on=G04
2026-12-03 15:57:52 UTC  APPLY  places=6 changed=5 page_sha256=98ba6cc5287e34a229eebdf44ae5e6d78479a7d98fb6fb6e0a9f4d76fc1c66fa answers_sha256=b427d645dcaa2b7a2efe13eda7ae57f27f50f1da47fe618aef385152db11b917 unknown_commands=0
2026-12-03 15:57:52 UTC  DONE  all conditions hold
```
