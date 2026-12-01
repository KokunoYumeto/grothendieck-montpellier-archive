# How the run worked: R83_10_83_136

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_10_83_136

Page: cote 83, scan 136. Written by tools/done.py from out/progress.log, 2026-12-01 18:16:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:16 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=11
2026-12-01 17:49:44 UTC  CROP  P05 P05_c01.jpg scan_box=311,361,487,529 size=700x668
2026-12-01 17:49:44 UTC  CROP  P06 P06_c01.jpg scan_box=1021,932,1250,1019 size=700x266
2026-12-01 17:49:44 UTC  CROP  P07 P07_c01.jpg scan_box=978,1150,1186,1242 size=700x310
2026-12-01 17:49:45 UTC  CROP  P11 P11_c01.jpg scan_box=1113,1312,1245,1380 size=700x361
2026-12-01 17:49:45 UTC  CROP  P12 P12_c01.jpg scan_box=356,1526,575,1619 size=700x297
2026-12-01 17:49:45 UTC  CROP  P15 P15_c01.jpg scan_box=289,1887,792,1996 size=700x152
2026-12-01 17:49:46 UTC  CROP  P17 P17_c01.jpg scan_box=1334,1800,1592,1910 size=700x298
2026-12-01 17:49:46 UTC  CROP  P18 P18_c01.jpg scan_box=808,1924,1066,2023 size=700x269
2026-12-01 17:49:46 UTC  CROP  P20 P20_c01.jpg scan_box=1153,2001,1571,2163 size=700x271
2026-12-01 17:50:16 UTC  CROP  P05 P05_c02.jpg scan_box=299,474,826,778 size=700x404 on=page.jpg
2026-12-01 17:50:17 UTC  CROP  P05 P05_c03.jpg scan_box=797,474,1356,746 size=700x341 on=page.jpg
2026-12-01 17:50:52 UTC  READINGS  places=10 letters=20 seen_sha256=abf0ff09f0530ac2f28a2d03c1ace582423a05e35bc343e5cdb89a457a29d0a3
2026-12-01 17:52:00 UTC  CROP  P18 P18_c02.jpg scan_box=19,1655,327,2298 size=335x700 on=page.jpg
2026-12-01 17:52:37 UTC  APPLY  places=10 changed=2 page_sha256=aff2a16f8929e9c24f55be13325824a8e00266b93497da5912008c691d2ef58b answers_sha256=44c775c7418b852bebbd22b7ccd4f08a51359c2b59de328e351368b70875d6d5 unknown_commands=0
2026-12-01 17:52:37 UTC  DONE  all conditions hold
2026-12-01 18:16:57 UTC  DONE  all conditions hold
```
