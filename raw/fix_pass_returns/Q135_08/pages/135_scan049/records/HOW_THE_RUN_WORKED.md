# How the run worked: Q135_08_135_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_08_135_049

Page: cote 135, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 08:12:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:09:46 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=34
2026-12-03 08:10:28 UTC  CROP  P13 P13_c01.jpg scan_box=359,800,542,869 size=700x264
2026-12-03 08:10:28 UTC  CROP  P15 P15_c01.jpg scan_box=645,866,777,941 size=700x398
2026-12-03 08:10:28 UTC  CROP  P15 P15_c02.jpg scan_box=1145,866,1188,938 size=418x700
2026-12-03 08:10:29 UTC  CROP  P15 P15_c03.jpg scan_box=417,998,462,1053 size=573x700
2026-12-03 08:10:29 UTC  CROP  P22 P22_c01.jpg scan_box=779,1404,827,1473 size=487x700
2026-12-03 08:10:29 UTC  CROP  P22 P22_c02.jpg scan_box=791,1559,840,1631 size=476x700
2026-12-03 08:10:29 UTC  CROP  P32 P32_c01.jpg scan_box=1196,1873,1243,1938 size=506x700
2026-12-03 08:10:29 UTC  CROP  P32 P32_c02.jpg scan_box=1284,1883,1458,1950 size=700x270
2026-12-03 08:10:29 UTC  CROP  P33 P33_c01.jpg scan_box=507,2084,685,2159 size=700x295
2026-12-03 08:10:30 UTC  CROP  P33 P33_c02.jpg scan_box=773,2184,837,2267 size=540x700
2026-12-03 08:10:30 UTC  CROP  P34 P34_c01.jpg scan_box=1161,2049,1317,2134 size=700x381
2026-12-03 08:10:30 UTC  CROP  P34 P34_c02.jpg scan_box=1428,2165,1492,2236 size=631x700
2026-12-03 08:11:08 UTC  READINGS  places=6 letters=11 seen_sha256=b5a5c35154331218b88ec4802950ba3b60ffdddc52bf3736b54235f478f5073a
2026-12-03 08:12:20 UTC  APPLY  places=6 changed=1 page_sha256=d1c3c57a87575b54452838e2ade73835b8b75f2000a16c324be961dd9144eb52 answers_sha256=fc59605b57741f01324f5b412319b431c02f4b9da74a7ea967abd8ff90057243 unknown_commands=0
2026-12-03 08:12:20 UTC  DONE  all conditions hold
```
