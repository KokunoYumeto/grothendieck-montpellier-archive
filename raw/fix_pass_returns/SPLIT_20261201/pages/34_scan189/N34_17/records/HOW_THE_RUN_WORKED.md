# How the run worked: N34_17_34_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_17_34_189

Page: cote 34, scan 189. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:04:09 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-01 18:05:05 UTC  CROP  P10 P10_c01.jpg scan_box=304,635,561,712 size=700x210
2026-12-01 18:05:05 UTC  CROP  P17 P17_c01.jpg scan_box=791,887,1038,962 size=700x213
2026-12-01 18:05:05 UTC  CROP  P19 P19_c01.jpg scan_box=332,1100,488,1167 size=700x301
2026-12-01 18:05:06 UTC  CROP  P24 P24_c01.jpg scan_box=1369,1213,1527,1289 size=700x337
2026-12-01 18:05:06 UTC  CROP  P24 P24_c02.jpg scan_box=336,1345,599,1427 size=700x218
2026-12-01 18:05:06 UTC  CROP  P26 P26_c01.jpg scan_box=933,1304,1257,1398 size=700x203
2026-12-01 18:05:06 UTC  CROP  P30 P30_c01.jpg scan_box=962,1474,1066,1559 size=700x572
2026-12-01 18:05:07 UTC  CROP  P40 P40_c01.jpg scan_box=507,1995,835,2061 size=700x141
2026-12-01 18:05:07 UTC  CROP  P40 P40_c02.jpg scan_box=804,1958,1003,2040 size=700x288
2026-12-01 18:05:07 UTC  CROP  P43 P43_c01.jpg scan_box=1206,2006,1321,2083 size=700x469
2026-12-01 18:05:50 UTC  READINGS  places=8 letters=16 seen_sha256=ef37b7f2feff452e2d7ae140e7f687f2f3b5c48fc4ce995182a5ccd030753814
2026-12-01 18:09:02 UTC  APPLY  places=8 changed=1 page_sha256=ff1f7e6324db27fc589933603e07953f6e93e1e633baa2a162b48bde694e09b9 answers_sha256=4f53b3c7b6f4617896ba62d96ffdfc30b4d1da6bb3c243051c378350c5206410 unknown_commands=0
2026-12-01 18:09:02 UTC  DONE  all conditions hold
2026-12-01 18:09:49 UTC  DONE  all conditions hold
```
