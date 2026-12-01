# How the run worked: FIXA99_78_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA99_78_100

Page: cote 78, scan 100. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:21:52 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-01 15:22:09 UTC  CROP  P01 P01_c01.jpg scan_box=1052,85,1162,154 size=700x439
2026-12-01 15:22:09 UTC  CROP  P02 P02_c01.jpg scan_box=1267,139,1409,224 size=700x419
2026-12-01 15:22:09 UTC  CROP  P03 P03_c01.jpg scan_box=596,374,716,490 size=700x677
2026-12-01 15:22:09 UTC  CROP  P04 P04_c01.jpg scan_box=551,774,756,873 size=700x338
2026-12-01 15:22:09 UTC  CROP  P04 P04_c02.jpg scan_box=772,764,947,890 size=700x504
2026-12-01 15:22:09 UTC  CROP  P04 P04_c03.jpg scan_box=1164,763,1365,887 size=700x432
2026-12-01 15:22:09 UTC  CROP  P04 P04_c04.jpg scan_box=570,902,901,1009 size=700x226
2026-12-01 15:22:09 UTC  CROP  P05 P05_c01.jpg scan_box=941,1148,1057,1237 size=700x537
2026-12-01 15:22:09 UTC  CROP  P07 P07_c01.jpg scan_box=393,1883,516,1969 size=700x489
2026-12-01 15:22:09 UTC  CROP  P08 P08_c01.jpg scan_box=703,2097,823,2208 size=700x648
2026-12-01 15:22:23 UTC  READINGS  places=7 letters=12 seen_sha256=db3a698c3e3a01220cfe69415386565f9bf3bef6b4345712a8844b8abf5022e2
2026-12-01 15:23:01 UTC  APPLY  places=7 changed=3 page_sha256=e8ca5648bcd9609feb9a188c89503f91002680084605b23098c39b170ee2138a answers_sha256=0db87a45a01da3f37e440c11718b1bddd37e468b6b8e32a1791d3e575fd23848 unknown_commands=0
2026-12-01 15:23:01 UTC  DONE  all conditions hold
2026-12-01 15:39:10 UTC  DONE  all conditions hold
```
