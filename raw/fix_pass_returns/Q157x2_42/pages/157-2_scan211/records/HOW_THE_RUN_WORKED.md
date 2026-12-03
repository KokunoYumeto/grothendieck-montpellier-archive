# How the run worked: Q157x2_42_157-2_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_42_157-2_211

Page: cote 157-2, scan 211. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:32 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=27
2026-12-03 15:49:42 UTC  CROP  P01 P01_c01.jpg scan_box=438,132,626,229 size=700x361
2026-12-03 15:49:42 UTC  CROP  P02 P02_c01.jpg scan_box=874,220,1002,302 size=700x448
2026-12-03 15:49:42 UTC  CROP  P03 P03_c01.jpg scan_box=1198,307,1321,374 size=700x381
2026-12-03 15:49:43 UTC  CROP  P04 P04_c01.jpg scan_box=958,376,1051,457 size=700x610
2026-12-03 15:49:43 UTC  CROP  P07 P07_c01.jpg scan_box=1439,550,1660,624 size=700x234
2026-12-03 15:49:43 UTC  CROP  P11 P11_c01.jpg scan_box=662,1274,726,1354 size=560x700
2026-12-03 15:49:43 UTC  CROP  P14 P14_c01.jpg scan_box=582,1425,847,1542 size=700x309
2026-12-03 15:49:44 UTC  CROP  P14 P14_c02.jpg scan_box=904,1374,1298,1501 size=700x226
2026-12-03 15:49:44 UTC  CROP  P16 P16_c01.jpg scan_box=591,1602,830,1717 size=700x337
2026-12-03 15:49:44 UTC  CROP  P16 P16_c02.jpg scan_box=1044,1564,1263,1692 size=700x409
2026-12-03 15:49:44 UTC  CROP  P17 P17_c01.jpg scan_box=1068,1791,1175,1882 size=700x595 on=G04
2026-12-03 15:49:45 UTC  CROP  P19 P19_c01.jpg scan_box=406,1935,848,2020 size=700x135 on=G04
2026-12-03 15:49:45 UTC  CROP  P20 P20_c01.jpg scan_box=719,1864,1002,1938 size=700x183 on=G04
2026-12-03 15:49:45 UTC  CROP  P22 P22_c01.jpg scan_box=1290,1982,1364,2069 size=595x700 on=G04
2026-12-03 15:49:45 UTC  CROP  P25 P25_c01.jpg scan_box=838,2117,1033,2214 size=700x348
2026-12-03 15:49:46 UTC  CROP  P28 P28_c01.jpg scan_box=17,45,437,732 size=428x700 on=G01
2026-12-03 15:51:26 UTC  CROP  P28 P28_c02.jpg scan_box=19,389,305,728 size=591x700 on=G01
2026-12-03 15:51:54 UTC  READINGS  places=14 letters=14 seen_sha256=cb1a45f350f98eaa915357191a4c0fc5d5c1abe6bad267ab9ea93b47725d6d7e
2026-12-03 15:53:52 UTC  CROP  P16 P16_c03.jpg scan_box=730,1601,828,1724 size=558x700
2026-12-03 15:55:15 UTC  APPLY  places=14 changed=12 page_sha256=7b7e706ddbf6e8c764a124f4139039e2e0c2a8e97243775a56d370ab7c92beef answers_sha256=c575f86f0f55110d715d8e9cabebfd993398d58aae9ccef9ba48976951d59ef2 unknown_commands=0
2026-12-03 15:55:15 UTC  DONE  all conditions hold
2026-12-03 16:07:45 UTC  DONE  all conditions hold
```
