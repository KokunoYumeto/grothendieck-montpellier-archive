# How the run worked: Q25_05_25_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_05_25_017

Page: cote 25, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:14:22 UTC  PLACES  places=5 pictures=6 his=0 placed_by_map=36
2026-12-03 18:15:02 UTC  CROP  P01 P01_c01.jpg scan_box=1155,621,1340,730 size=700x412
2026-12-03 18:15:02 UTC  CROP  P01 P01_c02.jpg scan_box=342,735,486,848 size=700x549
2026-12-03 18:15:02 UTC  CROP  P06 P06_c01.jpg scan_box=1294,959,1418,1049 size=700x508
2026-12-03 18:15:03 UTC  CROP  P07 P07_c01.jpg scan_box=299,1059,374,1138 size=665x700
2026-12-03 18:15:03 UTC  CROP  P26 P26_c01.jpg scan_box=229,1755,418,1835 size=700x296
2026-12-03 18:15:03 UTC  CROP  P36 P36_c01.jpg scan_box=498,2020,937,2137 size=700x187
2026-12-03 18:15:03 UTC  CROP  X02 X02_c01.jpg scan_box=331,1630,447,1706 size=700x459 on=G04
2026-12-03 18:15:44 UTC  CROP  X01 X01_c01.jpg scan_box=1063,845,1268,921 size=700x260 on=G02
2026-12-03 18:15:44 UTC  READINGS  places=5 letters=5 seen_sha256=17710a945e9aeb04fef8f70ed0a42d32060ee22641a75121bcefe164da1aefce
2026-12-03 18:18:10 UTC  CROP  X03 X03_c01.jpg scan_box=1121,919,1226,977 size=700x387 on=G02
2026-12-03 18:18:10 UTC  CROP  X04 X04_c01.jpg scan_box=1214,1208,1324,1263 size=700x350 on=G03
2026-12-03 18:20:22 UTC  APPLY  places=5 changed=8 page_sha256=6a507958d4948028c25a85d5559493c1d7649003618f43acf5ea5673a3429532 answers_sha256=36a5305d56b1adc3540dc6602c71c625cfc04ef70782c1b7bc30dcd3924d7ace unknown_commands=0
2026-12-03 18:20:23 UTC  DONE  all conditions hold
```
