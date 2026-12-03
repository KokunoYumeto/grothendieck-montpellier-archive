# How the run worked: Q157x1_49_157-1_249

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_49_157-1_249

Page: cote 157-1, scan 249. Written by tools/done.py from out/progress.log, 2026-12-03 21:30:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 21:18:26 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=10
2026-12-03 21:19:23 UTC  CROP  P01 P01_c01.jpg scan_box=241,44,315,126 size=632x700
2026-12-03 21:19:23 UTC  CROP  P03 P03_c01.jpg scan_box=851,307,973,436 size=662x700
2026-12-03 21:19:23 UTC  CROP  P03 P03_c02.jpg scan_box=985,325,1179,529 size=666x700
2026-12-03 21:19:23 UTC  CROP  P04 P04_c01.jpg scan_box=393,673,677,772 size=700x244
2026-12-03 21:19:23 UTC  CROP  P06 P06_c01.jpg scan_box=698,958,796,1051 size=700x664
2026-12-03 21:19:24 UTC  CROP  P08 P08_c01.jpg scan_box=355,1746,444,1880 size=465x700
2026-12-03 21:19:24 UTC  CROP  P09 P09_c01.jpg scan_box=325,1865,779,1969 size=700x160
2026-12-03 21:19:24 UTC  CROP  P10 P10_c01.jpg scan_box=1147,2016,1282,2124 size=700x560
2026-12-03 21:19:24 UTC  CROP  P10 P10_c02.jpg scan_box=1264,2121,1380,2234 size=700x682
2026-12-03 21:20:42 UTC  READINGS  places=7 letters=7 seen_sha256=9b6b3221f6128f10cfb4a246658c52cd4b2949d21ca85c830feb75418e0bd75a
2026-12-03 21:23:39 UTC  APPLY  places=7 changed=6 page_sha256=d4f75f7686a1d9eea24d8ae3f8af6934e7778bd60238515b4560300e81a66ac3 answers_sha256=43ff3a7451d932d008df5b37217d7ccdfb5df0b95effd109a335b95442e03f23 unknown_commands=0
2026-12-03 21:23:40 UTC  DONE  all conditions hold
2026-12-03 21:30:14 UTC  DONE  all conditions hold
```
