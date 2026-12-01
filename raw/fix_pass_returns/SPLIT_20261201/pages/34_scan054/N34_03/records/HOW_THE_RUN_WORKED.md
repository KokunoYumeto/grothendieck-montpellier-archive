# How the run worked: N34_03_34_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_03_34_054

Page: cote 34, scan 54. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:09:37 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-01 18:10:07 UTC  CROP  P06 P06_c01.jpg scan_box=544,969,780,1042 size=700x217
2026-12-01 18:10:07 UTC  CROP  P06 P06_c02.jpg scan_box=778,939,996,1013 size=700x238
2026-12-01 18:10:08 UTC  CROP  P06 P06_c03.jpg scan_box=946,937,1249,1005 size=700x157
2026-12-01 18:10:08 UTC  CROP  P14 P14_c01.jpg scan_box=574,1545,822,1617 size=700x203
2026-12-01 18:10:08 UTC  CROP  P14 P14_c02.jpg scan_box=835,1517,1076,1624 size=700x311
2026-12-01 18:10:08 UTC  CROP  P17 P17_c01.jpg scan_box=1141,1755,1247,1826 size=700x469
2026-12-01 18:10:09 UTC  CROP  P19 P19_c01.jpg scan_box=1129,1805,1361,1901 size=700x290
2026-12-01 18:10:18 UTC  CROP  P14 P14_c03.jpg scan_box=819,1670,979,1734 size=700x280 on=G03
2026-12-01 18:10:35 UTC  READINGS  places=4 letters=8 seen_sha256=f3dd456a794c7386e1d835596c1bc2728a231b51eb965f71bbbf36300235b5f6
2026-12-01 18:11:35 UTC  APPLY  places=4 changed=2 page_sha256=99b56c843502cc60cbd791547ffbaa369462f781b2cbf0f13ba32239f55d260b answers_sha256=8ef95124b1b335094c73c8789ec9d3052dde2353d2c0913cbaee7d15053be2f1 unknown_commands=0
2026-12-01 18:11:35 UTC  DONE  all conditions hold
2026-12-01 18:16:03 UTC  DONE  all conditions hold
2026-12-01 18:25:39 UTC  DONE  all conditions hold
```
