# How the run worked: N34_18_34_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_18_34_192

Page: cote 34, scan 192. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:48:40 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=9
2026-12-01 17:49:07 UTC  CROP  P03 P03_c01.jpg scan_box=689,282,1293,372 size=700x104
2026-12-01 17:49:07 UTC  CROP  P03 P03_c02.jpg scan_box=609,387,988,528 size=700x260
2026-12-01 17:49:08 UTC  CROP  P03 P03_c03.jpg scan_box=1001,388,1524,523 size=700x181
2026-12-01 17:49:08 UTC  CROP  P10 P10_c01.jpg scan_box=1107,1074,1396,1136 size=700x150
2026-12-01 17:49:08 UTC  CROP  P14 P14_c01.jpg scan_box=506,1349,683,1400 size=700x202
2026-12-01 17:49:09 UTC  CROP  P15 P15_c01.jpg scan_box=541,1426,675,1489 size=700x329
2026-12-01 17:49:09 UTC  CROP  P27 P27_c01.jpg scan_box=957,1771,1412,1865 size=700x145
2026-12-01 17:49:26 UTC  READINGS  places=5 letters=10 seen_sha256=66dc3b60fb6f26b6c278498d44cd96aa6ba7a96ece118a7ff92a740c31a24d64
2026-12-01 17:49:38 UTC  CROP  P15 P15_c02.jpg scan_box=556,1432,636,1483 size=700x446
2026-12-01 17:50:04 UTC  APPLY  places=5 changed=2 page_sha256=262f72bee06ccc0663aeceb430096a754e19ac556f22307f03dc89060bcadba3 answers_sha256=1c293034438a403806657881f77e9e0d738835375a0e1c248dee5a76c3ecc3cc unknown_commands=0
2026-12-01 17:50:05 UTC  DONE  all conditions hold
2026-12-01 18:02:39 UTC  DONE  all conditions hold
```
