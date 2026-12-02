# How the run worked: Q14_07_14_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_07_14_007

Page: cote 14, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:20 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=27
2026-12-02 13:08:46 UTC  CROP  P01 P01_c01.jpg scan_box=212,54,507,169 size=700x273 on=page.jpg
2026-12-02 13:08:46 UTC  CROP  P02 P02_c01.jpg scan_box=525,59,794,141 size=700x213
2026-12-02 13:08:47 UTC  CROP  P03 P03_c01.jpg scan_box=874,82,1107,149 size=700x201
2026-12-02 13:08:47 UTC  CROP  P06 P06_c01.jpg scan_box=1047,498,1533,587 size=700x128
2026-12-02 13:08:47 UTC  CROP  P09 P09_c01.jpg scan_box=1126,750,1238,844 size=700x588
2026-12-02 13:08:48 UTC  CROP  P12 P12_c01.jpg scan_box=607,983,715,1085 size=700x661
2026-12-02 13:08:48 UTC  CROP  P13 P13_c01.jpg scan_box=243,1105,711,1195 size=700x135
2026-12-02 13:08:48 UTC  CROP  P14 P14_c01.jpg scan_box=652,1216,927,1284 size=700x173
2026-12-02 13:08:49 UTC  CROP  P16 P16_c01.jpg scan_box=1354,1166,1619,1267 size=700x267
2026-12-02 13:08:49 UTC  CROP  P17 P17_c01.jpg scan_box=23,1280,392,1386 size=700x201
2026-12-02 13:08:49 UTC  CROP  P17 P17_c02.jpg scan_box=356,1261,863,1358 size=700x134
2026-12-02 13:08:49 UTC  CROP  P18 P18_c01.jpg scan_box=240,1308,929,1456 size=700x150
2026-12-02 13:08:49 UTC  CROP  P19 P19_c01.jpg scan_box=371,1428,683,1550 size=700x274
2026-12-02 13:08:50 UTC  CROP  P20 P20_c01.jpg scan_box=1435,1396,1543,1508 size=675x700
2026-12-02 13:08:50 UTC  CROP  P21 P21_c01.jpg scan_box=260,1560,645,1672 size=700x204
2026-12-02 13:08:50 UTC  CROP  P23 P23_c01.jpg scan_box=268,1788,385,1894 size=700x634
2026-12-02 13:08:50 UTC  CROP  P26 P26_c01.jpg scan_box=584,1976,843,2077 size=700x273
2026-12-02 13:08:51 UTC  CROP  P24 P24_c01.jpg scan_box=386,1771,517,1876 size=700x561
2026-12-02 13:11:29 UTC  READINGS  places=16 letters=30 seen_sha256=a96540dcd7405c5ca702529dbc42e1409a724ed573ce8253591414b75a8301d6
2026-12-02 13:14:07 UTC  CROP  X01 X01_c01.jpg scan_box=1182,941,1688,1077 size=700x188 on=G03
2026-12-02 13:16:46 UTC  APPLY  places=16 changed=8 page_sha256=4cb4ef287be6f090a3ff6852308e529a88361d9268786926c920a21a1a08b9e5 answers_sha256=b29e6457a1dea10bdfcfc40d19293ffa707b9706e3c62a626de03981ae66cfbf unknown_commands=0
2026-12-02 13:16:46 UTC  DONE  all conditions hold
2026-12-02 13:18:46 UTC  DONE  all conditions hold
```
