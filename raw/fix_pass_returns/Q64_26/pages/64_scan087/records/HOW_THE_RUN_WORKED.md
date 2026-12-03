# How the run worked: Q64_26_64_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_26_64_087

Page: cote 64, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:30 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-03 15:18:18 UTC  CROP  P02 P02_c01.jpg scan_box=693,303,1026,411 size=700x227
2026-12-03 15:18:18 UTC  CROP  P02 P02_c02.jpg scan_box=1133,265,1513,417 size=700x280
2026-12-03 15:18:19 UTC  CROP  P03 P03_c01.jpg scan_box=543,595,698,716 size=700x546
2026-12-03 15:18:20 UTC  CROP  P04 P04_c01.jpg scan_box=1156,476,1363,625 size=700x504
2026-12-03 15:18:20 UTC  CROP  P05 P05_c01.jpg scan_box=1189,704,1507,796 size=700x203
2026-12-03 15:18:21 UTC  CROP  P06 P06_c01.jpg scan_box=1392,812,1672,937 size=700x312
2026-12-03 15:18:21 UTC  CROP  P08 P08_c01.jpg scan_box=838,1208,1113,1331 size=700x313
2026-12-03 15:18:22 UTC  CROP  P10 P10_c01.jpg scan_box=518,1608,865,1695 size=700x176
2026-12-03 15:18:22 UTC  CROP  P10 P10_c02.jpg scan_box=867,1583,1249,1687 size=700x191
2026-12-03 15:18:23 UTC  CROP  P11 P11_c01.jpg scan_box=622,1729,746,1803 size=700x418
2026-12-03 15:18:24 UTC  CROP  P12 P12_c01.jpg scan_box=493,1833,834,1956 size=700x252
2026-12-03 15:18:24 UTC  CROP  P12 P12_c02.jpg scan_box=943,1788,1302,1937 size=700x291
2026-12-03 15:18:25 UTC  CROP  P13 P13_c01.jpg scan_box=1006,1966,1134,2042 size=700x416
2026-12-03 15:18:25 UTC  CROP  P14 P14_c01.jpg scan_box=964,1902,1559,1990 size=700x104
2026-12-03 15:18:26 UTC  CROP  P16 P16_c01.jpg scan_box=469,2183,630,2273 size=700x391
2026-12-03 15:19:57 UTC  READINGS  places=12 letters=22 seen_sha256=7c4e5ec142c5c61638a5d0639c5941926b8dd3743975aa747d3931b311145fa0
2026-12-03 15:21:35 UTC  APPLY  places=12 changed=8 page_sha256=ac0c59c0e9a886fbf5205a982de5eec4e56a1816ed39fbd982bed3a456c49c99 answers_sha256=ab92403b837f257c1ffc5709f63c039ec5fc4f0cd44a65535d64671a45c9a18f unknown_commands=0
2026-12-03 15:21:36 UTC  DONE  all conditions hold
```
