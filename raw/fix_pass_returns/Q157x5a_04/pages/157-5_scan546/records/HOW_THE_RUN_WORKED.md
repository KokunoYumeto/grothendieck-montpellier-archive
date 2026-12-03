# How the run worked: Q157x5a_04_157-5_546

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_04_157-5_546

Page: cote 157-5, scan 546. Written by tools/done.py from out/progress.log, 2026-12-03 18:38:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:34:05 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=21
2026-12-03 18:34:47 UTC  CROP  P03 P03_c01.jpg scan_box=1176,224,1261,290 size=700x544
2026-12-03 18:34:47 UTC  CROP  P05 P05_c01.jpg scan_box=288,355,428,438 size=700x415 on=G01
2026-12-03 18:34:47 UTC  CROP  P10 P10_c01.jpg scan_box=307,964,604,1144 size=700x424
2026-12-03 18:34:47 UTC  CROP  P12 P12_c01.jpg scan_box=1078,1089,1356,1201 size=700x282
2026-12-03 18:34:48 UTC  CROP  P13 P13_c01.jpg scan_box=721,1363,1000,1455 size=700x231
2026-12-03 18:34:48 UTC  CROP  P14 P14_c01.jpg scan_box=1287,1325,1492,1399 size=700x253
2026-12-03 18:34:48 UTC  CROP  P15 P15_c01.jpg scan_box=674,1469,957,1580 size=700x275
2026-12-03 18:34:48 UTC  CROP  P17 P17_c01.jpg scan_box=1124,1665,1278,1739 size=700x336
2026-12-03 18:34:48 UTC  CROP  P21 P21_c01.jpg scan_box=978,2103,1231,2192 size=700x246
2026-12-03 18:36:14 UTC  READINGS  places=8 letters=8 seen_sha256=473f623a8d6de1daaac21be2180d4afc1b9fa5a3c1f0813f16cdc1aabb63f4d0
2026-12-03 18:37:55 UTC  CROP  P17 P17_c02.jpg scan_box=378,470,463,568 size=607x700 on=G01
2026-12-03 18:37:55 UTC  CROP  P14 P14_c02.jpg scan_box=304,1982,570,2095 size=700x297 on=G03
2026-12-03 18:38:36 UTC  APPLY  places=8 changed=8 page_sha256=c1cbef931074df17a56ff32b00fbab9f235b751ad6a52968bbefcacd739fce5c answers_sha256=96b3039bf5030d7401ddbb05740db46a6cff9b60fa09198ea1254b50a8196aa2 unknown_commands=0
2026-12-03 18:38:36 UTC  DONE  all conditions hold
```
