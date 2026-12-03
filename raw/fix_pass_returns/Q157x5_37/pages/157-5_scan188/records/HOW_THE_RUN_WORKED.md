# How the run worked: Q157x5_37_157-5_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_37_157-5_188

Page: cote 157-5, scan 188. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:45:27 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=9
2026-12-03 20:45:36 UTC  CROP  P05 P05_c01.jpg scan_box=472,1340,999,1499 size=700x211
2026-12-03 20:45:36 UTC  CROP  P05 P05_c02.jpg scan_box=970,1272,1337,1441 size=700x322
2026-12-03 20:45:36 UTC  CROP  P07 P07_c01.jpg scan_box=1338,1290,1686,1610 size=700x644 on=page.jpg
2026-12-03 20:45:36 UTC  CROP  P08 P08_c01.jpg scan_box=454,1735,962,1937 size=700x278
2026-12-03 20:45:36 UTC  CROP  P08 P08_c02.jpg scan_box=944,1692,1541,1884 size=700x225
2026-12-03 20:45:36 UTC  CROP  P08 P08_c03.jpg scan_box=875,1870,1472,2050 size=700x211
2026-12-03 20:45:36 UTC  CROP  P08 P08_c04.jpg scan_box=1134,1999,1574,2220 size=700x352
2026-12-03 20:45:36 UTC  CROP  P09 P09_c01.jpg scan_box=189,2205,759,2349 size=700x177
2026-12-03 20:45:36 UTC  CROP  P09 P09_c02.jpg scan_box=880,2186,1427,2333 size=700x188
2026-12-03 20:45:47 UTC  CROP  P01 P01_c01.jpg scan_box=623,478,1193,603 size=700x154
2026-12-03 20:45:47 UTC  CROP  P02 P02_c01.jpg scan_box=1205,410,1648,566 size=700x247
2026-12-03 20:45:47 UTC  CROP  P03 P03_c01.jpg scan_box=498,884,1170,1086 size=700x210
2026-12-03 20:45:47 UTC  CROP  P04 P04_c01.jpg scan_box=397,1242,1007,1422 size=700x207
2026-12-03 20:45:47 UTC  CROP  P06 P06_c01.jpg scan_box=451,1474,916,1711 size=700x357
2026-12-03 20:46:00 UTC  READINGS  places=4 letters=4 seen_sha256=ed6f3f591ff644df525af382a622043518e966015d5affc5ac33a3e7d7ef324e
2026-12-03 20:46:24 UTC  APPLY  places=4 changed=4 page_sha256=6c43319d31161f50184817a259ca58112b3a75e6b5242179a1270051312ecdda answers_sha256=1fd22b754d556f2fff5f3e3b0cb8ff21bb311a21a2944afca7831b9f8ebaac4f unknown_commands=0
2026-12-03 20:46:24 UTC  DONE  all conditions hold
2026-12-03 20:47:56 UTC  DONE  all conditions hold
```
