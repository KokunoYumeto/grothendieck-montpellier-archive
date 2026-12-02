# How the run worked: Q50_01_50_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q50_01_50_009

Page: cote 50, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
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
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:30 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-02 12:12:17 UTC  CROP  P01 P01_c01.jpg scan_box=841,67,996,177 size=700x497
2026-12-02 12:12:17 UTC  CROP  P02 P02_c01.jpg scan_box=1037,74,1208,149 size=700x307
2026-12-02 12:12:17 UTC  CROP  P04 P04_c01.jpg scan_box=788,240,974,304 size=700x241 on=G01
2026-12-02 12:12:17 UTC  CROP  P05 P05_c01.jpg scan_box=691,540,880,645 size=700x389
2026-12-02 12:12:17 UTC  CROP  P06 P06_c01.jpg scan_box=497,703,804,810 size=700x244
2026-12-02 12:12:18 UTC  CROP  P07 P07_c01.jpg scan_box=291,800,737,900 size=700x157
2026-12-02 12:12:18 UTC  CROP  P07 P07_c02.jpg scan_box=1357,757,1669,865 size=700x242
2026-12-02 12:12:18 UTC  CROP  P08 P08_c01.jpg scan_box=313,923,521,996 size=700x246
2026-12-02 12:12:18 UTC  CROP  P09 P09_c01.jpg scan_box=556,1022,1133,1106 size=700x102
2026-12-02 12:12:19 UTC  CROP  P10 P10_c01.jpg scan_box=1180,1017,1269,1096 size=700x621
2026-12-02 12:12:19 UTC  CROP  P11 P11_c01.jpg scan_box=1147,1009,1672,1143 size=700x179 on=page.jpg
2026-12-02 12:12:19 UTC  CROP  P12 P12_c01.jpg scan_box=591,1077,1013,1153 size=700x126
2026-12-02 12:12:19 UTC  CROP  P14 P14_c01.jpg scan_box=440,1218,947,1329 size=700x153
2026-12-02 12:12:19 UTC  CROP  P16 P16_c01.jpg scan_box=1009,1412,1189,1546 size=700x521
2026-12-02 12:12:20 UTC  CROP  P17 P17_c01.jpg scan_box=15,895,308,1272 size=544x700
2026-12-02 12:12:20 UTC  CROP  P17 P17_c02.jpg scan_box=22,1218,410,1655 size=622x700
2026-12-02 12:12:20 UTC  CROP  X01 X01_c01.jpg scan_box=770,146,974,226 size=700x275 on=G01
2026-12-02 12:14:04 UTC  CROP  P09 P09_c02.jpg scan_box=562,1023,664,1104 size=700x556 on=G04
2026-12-02 12:14:04 UTC  CROP  P12 P12_c02.jpg scan_box=866,1070,1015,1154 size=700x395 on=G04
2026-12-02 12:14:58 UTC  READINGS  places=16 letters=30 seen_sha256=209588451b57268db975c4c1d3684f9151a810fa5906c951ee3d3c0bd8de82f4
2026-12-02 12:18:28 UTC  APPLY  places=16 changed=6 page_sha256=4876386bdb074c5c6c1df9b0e4d32dc3d7b09f1eeab5f7f6030431ff5a14c870 answers_sha256=f72cc3dd8c8ab263ca61835e50d06a97bbb6b264c86b4d9bc1476c5e47e1f705 unknown_commands=0
2026-12-02 12:18:28 UTC  DONE  all conditions hold
2026-12-02 12:21:35 UTC  DONE  all conditions hold
```
