# How the run worked: Q137_07_137_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_07_137_028

Page: cote 137, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: X02 (none (G02 x1.00)), X04 (none (G06 x1.00)).

## The log

```
2026-12-03 15:23:49 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=11
2026-12-03 15:24:29 UTC  CROP  P01 P01_c01.jpg scan_box=717,61,1024,134 size=700x166
2026-12-03 15:24:29 UTC  CROP  P02 P02_c01.jpg scan_box=1177,201,1377,280 size=700x276
2026-12-03 15:24:29 UTC  CROP  P04 P04_c01.jpg scan_box=802,370,1272,457 size=700x130
2026-12-03 15:24:29 UTC  CROP  P04 P04_c02.jpg scan_box=401,367,1501,483 size=700x74 on=page.jpg
2026-12-03 15:24:30 UTC  CROP  P05 P05_c01.jpg scan_box=358,551,467,630 size=700x507
2026-12-03 15:24:30 UTC  CROP  P07 P07_c01.jpg scan_box=353,630,912,706 size=700x95
2026-12-03 15:24:30 UTC  CROP  P08 P08_c01.jpg scan_box=364,1022,565,1096 size=700x258
2026-12-03 15:24:30 UTC  CROP  P09 P09_c01.jpg scan_box=557,1019,684,1104 size=700x469
2026-12-03 15:24:31 UTC  CROP  P10 P10_c01.jpg scan_box=561,1238,1143,1309 size=700x85
2026-12-03 15:24:31 UTC  CROP  P11 P11_c01.jpg scan_box=1296,1381,1490,1504 size=700x444 on=page.jpg
2026-12-03 15:26:27 UTC  READINGS  places=8 letters=15 seen_sha256=b8b2229e0e7d0edaf8b8cf6a4202dbafda22e36374d7ba3f41f5fa60f644a9f7
2026-12-03 15:28:02 UTC  CROP  X03 X03_c01.jpg scan_box=1041,1009,1246,1098 size=700x304 on=G04
2026-12-03 15:29:24 UTC  APPLY  places=8 changed=10 page_sha256=c187e97704271252ea70ac264c4a81512f8bcb19b69980968fee28319b747f48 answers_sha256=2e2a2b64af29aef5de984a82e513908963e5c5ebb2e1aee9316b7c3d0512969d unknown_commands=0
2026-12-03 15:29:24 UTC  DONE  all conditions hold
```
