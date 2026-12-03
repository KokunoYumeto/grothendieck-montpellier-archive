# How the run worked: Q157x4_39_157-4_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_39_157-4_195

Page: cote 157-4, scan 195. Written by tools/done.py from out/progress.log, 2026-12-03 17:43:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:20:59 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-03 17:21:43 UTC  CROP  P02 P02_c01.jpg scan_box=708,165,946,288 size=700x362
2026-12-03 17:21:43 UTC  CROP  P02 P02_c02.jpg scan_box=1119,148,1450,228 size=700x169
2026-12-03 17:21:43 UTC  CROP  P03 P03_c01.jpg scan_box=1319,451,1424,529 size=700x520
2026-12-03 17:21:44 UTC  CROP  P03 P03_c02.jpg scan_box=943,553,1068,637 size=700x470
2026-12-03 17:21:44 UTC  CROP  P04 P04_c01.jpg scan_box=864,688,984,790 size=700x595
2026-12-03 17:21:44 UTC  CROP  P05 P05_c01.jpg scan_box=264,938,450,1031 size=700x350
2026-12-03 17:21:44 UTC  CROP  P06 P06_c01.jpg scan_box=701,913,850,989 size=700x357
2026-12-03 17:21:44 UTC  CROP  P12 P12_c01.jpg scan_box=1031,1684,1237,1785 size=700x343
2026-12-03 17:21:44 UTC  CROP  P13 P13_c01.jpg scan_box=476,1922,569,1992 size=700x527
2026-12-03 17:21:45 UTC  CROP  P16 P16_c01.jpg scan_box=1401,1887,1564,1977 size=700x387
2026-12-03 17:21:45 UTC  CROP  P17 P17_c01.jpg scan_box=484,2056,767,2126 size=700x173 on=G05
2026-12-03 17:21:45 UTC  CROP  P18 P18_c01.jpg scan_box=673,2117,729,2194 size=509x700
2026-12-03 17:21:45 UTC  CROP  P18 P18_c02.jpg scan_box=1481,2051,1557,2117 size=700x608
2026-12-03 17:22:51 UTC  READINGS  places=10 letters=10 seen_sha256=6b7a2b1cb93683a27c1990577d3599161479d65899a47add162fb5782a626b89
2026-12-03 17:25:22 UTC  APPLY  places=10 changed=9 page_sha256=a9a2523e1aa47b98f499dc17f9a17bf004371999968b4638dccd88710424ca10 answers_sha256=8dcf71980e166578a1bdd11115686d0d2f029829f239bb9a79565660e399f923 unknown_commands=0
2026-12-03 17:25:22 UTC  DONE  all conditions hold
2026-12-03 17:43:05 UTC  DONE  all conditions hold
```
