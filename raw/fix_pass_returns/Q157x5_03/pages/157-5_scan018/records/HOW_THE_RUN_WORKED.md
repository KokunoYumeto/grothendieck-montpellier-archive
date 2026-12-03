# How the run worked: Q157x5_03_157-5_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_03_157-5_018

Page: cote 157-5, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:46 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-03 17:14:57 UTC  CROP  P01 P01_c01.jpg scan_box=1366,56,1501,138 size=700x425
2026-12-03 17:14:58 UTC  CROP  P02 P02_c01.jpg scan_box=256,146,616,246 size=700x194
2026-12-03 17:14:58 UTC  CROP  P03 P03_c01.jpg scan_box=728,211,926,328 size=700x414
2026-12-03 17:14:58 UTC  CROP  P03 P03_c02.jpg scan_box=1036,183,1299,286 size=700x274
2026-12-03 17:14:58 UTC  CROP  P05 P05_c01.jpg scan_box=1012,439,1562,535 size=700x122
2026-12-03 17:14:58 UTC  CROP  P05 P05_c02.jpg scan_box=739,872,1118,982 size=700x203
2026-12-03 17:14:58 UTC  CROP  P07 P07_c01.jpg scan_box=307,1558,520,1659 size=700x332
2026-12-03 17:14:59 UTC  CROP  P09 P09_c01.jpg scan_box=1039,1494,1237,1576 size=700x290
2026-12-03 17:14:59 UTC  CROP  P14 P14_c01.jpg scan_box=749,2039,963,2125 size=700x281
2026-12-03 17:14:59 UTC  CROP  P15 P15_c01.jpg scan_box=1031,2059,1230,2155 size=700x338
2026-12-03 17:14:59 UTC  CROP  P17 P17_c01.jpg scan_box=518,2174,595,2251 size=700x700
2026-12-03 17:14:59 UTC  CROP  P18 P18_c01.jpg scan_box=860,2226,1483,2323 size=700x109
2026-12-03 17:15:00 UTC  CROP  X01 X01_c01.jpg scan_box=805,1752,1098,1829 size=700x184 on=G04
2026-12-03 17:15:00 UTC  CROP  X02 X02_c01.jpg scan_box=314,2184,531,2283 size=700x319 on=G05
2026-12-03 17:16:28 UTC  READINGS  places=10 letters=10 seen_sha256=8a33a750eaeca9224f3e126049261b2a39193eb00c9f301278add3c72732a836
2026-12-03 17:19:12 UTC  APPLY  places=10 changed=8 page_sha256=d1b93e519f0a349dfea11c2051500c60c1d383ce408eeb9bee8caf1321fd97c8 answers_sha256=8662e7449464b9f3df4f1f81412c43d66421f39fbf0c5a879298da10999bfe1a unknown_commands=0
2026-12-03 17:19:12 UTC  DONE  all conditions hold
2026-12-03 17:19:33 UTC  DONE  all conditions hold
```
