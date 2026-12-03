# How the run worked: Q157x4_19_157-4_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_19_157-4_096

Page: cote 157-4, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:11 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=18
2026-12-03 20:14:21 UTC  CROP  P01 P01_c01.jpg scan_box=167,65,960,212 size=700x130
2026-12-03 20:14:21 UTC  CROP  P01 P01_c02.jpg scan_box=222,192,836,421 size=700x261
2026-12-03 20:14:21 UTC  CROP  P01 P01_c03.jpg scan_box=784,118,1647,364 size=700x200
2026-12-03 20:14:21 UTC  CROP  P05 P05_c01.jpg scan_box=1300,795,1628,923 size=700x273
2026-12-03 20:14:21 UTC  CROP  P06 P06_c01.jpg scan_box=1125,1101,1537,1258 size=700x267
2026-12-03 20:14:21 UTC  CROP  P13 P13_c01.jpg scan_box=600,1953,783,2058 size=700x402
2026-12-03 20:14:21 UTC  CROP  P14 P14_c01.jpg scan_box=1240,1954,1430,2011 size=700x210
2026-12-03 20:14:21 UTC  CROP  P15 P15_c01.jpg scan_box=1230,1841,1649,1979 size=700x231
2026-12-03 20:14:21 UTC  CROP  P16 P16_c01.jpg scan_box=690,2110,884,2211 size=700x364
2026-12-03 20:14:22 UTC  CROP  P17 P17_c01.jpg scan_box=387,2218,1187,2302 size=700x74
2026-12-03 20:14:22 UTC  CROP  P18 P18_c01.jpg scan_box=1131,2199,1395,2327 size=700x339
2026-12-03 20:14:22 UTC  CROP  P19 P19_c01.jpg scan_box=11,147,343,622 size=489x700 on=page.jpg
2026-12-03 20:14:22 UTC  CROP  P20 P20_c01.jpg scan_box=11,1928,247,2319 size=423x700 on=page.jpg
2026-12-03 20:15:53 UTC  CROP  P11 P11_c01.jpg scan_box=679,1572,875,1710 size=700x493 on=G02
2026-12-03 20:15:53 UTC  CROP  X01 X01_c01.jpg scan_box=1138,1575,1367,1683 size=700x330 on=G02
2026-12-03 20:16:24 UTC  READINGS  places=11 letters=11 seen_sha256=8e3607eecd32d92ae72a6c30f51c6896030801cb6f28e2c0a9c25ad7c4e56f52
2026-12-03 20:17:37 UTC  APPLY-STOPPED  rows P01 and P19 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:17:44 UTC  APPLY  places=11 changed=7 page_sha256=2550107696c5c6d9776345fc107df056ec2881cf47931433d25ead72cd858038 answers_sha256=e5a1b442aa6796cb45a64039901ed00b56897a37e63e513a0b280758abe5ebac unknown_commands=0
2026-12-03 20:17:44 UTC  DONE  all conditions hold
2026-12-03 20:17:52 UTC  DONE  all conditions hold
```
