# How the run worked: Q157x5_16_157-5_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_16_157-5_080

Page: cote 157-5, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:43 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 15:45:31 UTC  CROP  P01 P01_c01.jpg scan_box=509,117,603,219 size=645x700
2026-12-03 15:45:31 UTC  CROP  P03 P03_c01.jpg scan_box=270,539,368,609 size=700x500
2026-12-03 15:45:31 UTC  CROP  P04 P04_c01.jpg scan_box=1072,890,1308,988 size=700x291
2026-12-03 15:45:31 UTC  CROP  P05 P05_c01.jpg scan_box=1314,870,1469,981 size=700x501
2026-12-03 15:45:32 UTC  CROP  P07 P07_c01.jpg scan_box=915,1100,1169,1235 size=700x372
2026-12-03 15:45:32 UTC  CROP  P09 P09_c01.jpg scan_box=540,1388,642,1462 size=700x508
2026-12-03 15:45:32 UTC  CROP  P11 P11_c01.jpg scan_box=795,1566,1098,1675 size=700x252 on=G04
2026-12-03 15:45:33 UTC  CROP  P12 P12_c01.jpg scan_box=1300,1646,1392,1713 size=700x510 on=G04
2026-12-03 15:45:33 UTC  CROP  P14 P14_c01.jpg scan_box=761,1870,857,1950 size=700x583
2026-12-03 15:45:33 UTC  CROP  P15 P15_c01.jpg scan_box=752,1968,951,2047 size=700x278
2026-12-03 15:45:34 UTC  CROP  P16 P16_c01.jpg scan_box=1293,1923,1489,1988 size=700x232
2026-12-03 15:46:31 UTC  READINGS  places=11 letters=11 seen_sha256=6700651f68433c5d187f4472e07157ad964b04163befc826a5761d52a9d47a16
2026-12-03 15:47:48 UTC  CROP  X01 X01_c01.jpg scan_box=978,1942,1101,2020 size=700x444 on=G04
2026-12-03 15:47:48 UTC  CROP  P07 P07_c02.jpg scan_box=948,1129,1069,1205 size=700x440
2026-12-03 15:49:35 UTC  APPLY  places=11 changed=8 page_sha256=1a1288905ebfcc46a57fba1790e33ee72adb98a71f70ad9401c275d101f353e4 answers_sha256=fc84bec1e4da9cea4a324abb430cf66efc1eb3cbcf998d49ff9e312cabb1aeaf unknown_commands=0
2026-12-03 15:49:35 UTC  DONE  all conditions hold
```
