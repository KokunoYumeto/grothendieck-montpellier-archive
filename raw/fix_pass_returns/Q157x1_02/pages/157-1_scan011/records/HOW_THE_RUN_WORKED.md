# How the run worked: Q157x1_02_157-1_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_02_157-1_011

Page: cote 157-1, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:28:00 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=12
2026-12-03 18:29:07 UTC  CROP  P02 P02_c01.jpg scan_box=529,564,713,666 size=700x388
2026-12-03 18:29:07 UTC  CROP  P02 P02_c02.jpg scan_box=708,581,864,669 size=700x395
2026-12-03 18:29:08 UTC  CROP  P03 P03_c01.jpg scan_box=718,683,818,746 size=700x441
2026-12-03 18:29:08 UTC  CROP  P04 P04_c01.jpg scan_box=527,793,637,852 size=700x375
2026-12-03 18:29:08 UTC  CROP  P05 P05_c01.jpg scan_box=865,790,990,846 size=700x314
2026-12-03 18:29:08 UTC  CROP  P06 P06_c01.jpg scan_box=680,897,822,955 size=700x286
2026-12-03 18:29:08 UTC  CROP  P07 P07_c01.jpg scan_box=802,1350,1020,1471 size=700x389
2026-12-03 18:29:08 UTC  CROP  P07 P07_c02.jpg scan_box=1294,1341,1514,1448 size=700x340
2026-12-03 18:29:09 UTC  CROP  P09 P09_c01.jpg scan_box=661,1718,899,1833 size=700x338
2026-12-03 18:29:09 UTC  CROP  P09 P09_c02.jpg scan_box=1178,1676,1296,1791 size=700x682
2026-12-03 18:29:09 UTC  CROP  P10 P10_c01.jpg scan_box=530,1937,636,2026 size=700x588
2026-12-03 18:29:09 UTC  CROP  P11 P11_c01.jpg scan_box=1033,2004,1371,2091 size=700x180
2026-12-03 18:30:32 UTC  READINGS  places=9 letters=9 seen_sha256=1b1d40bb86f9947dee1067a78ad4dd18f9d4ab4fd92f650f18565b7ccc249e68
2026-12-03 18:32:49 UTC  CROP  X01 X01_c01.jpg scan_box=1363,1894,1487,1988 size=700x531 on=G04
2026-12-03 18:32:49 UTC  CROP  X02 X02_c01.jpg scan_box=532,1068,1216,1212 size=700x147 on=page.jpg
2026-12-03 18:35:29 UTC  APPLY  places=9 changed=9 page_sha256=d43a28a7cc52c9cdbf9398cfd2dd32389809d156bd72cd45c49f4bafcb5aa6b0 answers_sha256=4719f68d702e010039964a6fcdc562d42cbfb31537a4dc4f714c182c14984342 unknown_commands=0
2026-12-03 18:35:29 UTC  DONE  all conditions hold
2026-12-03 18:36:16 UTC  DONE  all conditions hold
```
