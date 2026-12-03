# How the run worked: Q57_27_57_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_27_57_153

Page: cote 57, scan 153. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:07:46 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=11
2026-12-03 12:09:18 UTC  CROP  P02 P02_c01.jpg scan_box=375,691,654,960 size=700x675
2026-12-03 12:09:18 UTC  CROP  P03 P03_c01.jpg scan_box=579,789,673,895 size=621x700
2026-12-03 12:09:18 UTC  CROP  P04 P04_c01.jpg scan_box=673,708,1047,818 size=700x206
2026-12-03 12:09:18 UTC  CROP  P05 P05_c01.jpg scan_box=1294,680,1454,769 size=700x389
2026-12-03 12:09:18 UTC  CROP  P06 P06_c01.jpg scan_box=1499,682,1663,767 size=700x363
2026-12-03 12:09:19 UTC  CROP  P07 P07_c01.jpg scan_box=188,1000,696,1180 size=700x248
2026-12-03 12:09:19 UTC  CROP  P07 P07_c02.jpg scan_box=814,985,1215,1198 size=700x372
2026-12-03 12:09:19 UTC  CROP  P07 P07_c03.jpg scan_box=1353,957,1793,1215 size=700x410
2026-12-03 12:09:19 UTC  CROP  P09 P09_c01.jpg scan_box=695,1180,954,1263 size=700x224 on=G01
2026-12-03 12:09:19 UTC  CROP  P11 P11_c01.jpg scan_box=1494,1274,1743,1431 size=700x441
2026-12-03 12:09:19 UTC  CROP  P12 P12_c01.jpg scan_box=1317,1355,1467,1405 size=700x233
2026-12-03 12:09:19 UTC  CROP  P15 P15_c01.jpg scan_box=1484,1431,1743,1489 size=700x157 on=G02
2026-12-03 12:09:20 UTC  CROP  P16 P16_c01.jpg scan_box=609,2016,929,2127 size=700x243
2026-12-03 12:09:20 UTC  CROP  P17 P17_c01.jpg scan_box=715,2117,905,2230 size=700x416 on=page.jpg
2026-12-03 12:09:20 UTC  CROP  P18 P18_c01.jpg scan_box=1086,1573,1722,1996 size=700x466 on=page.jpg
2026-12-03 12:10:46 UTC  READINGS  places=13 letters=25 seen_sha256=b7ee7c6b35196f471037846ff0866ac84326d415eede7c2d89e364baccde9238
2026-12-03 12:12:26 UTC  CROP  X01 X01_c01.jpg scan_box=812,1937,1113,2036 size=700x230 on=G03
2026-12-03 12:14:00 UTC  APPLY  places=13 changed=6 page_sha256=d9d510713a05bbbf6447909519fe59ad44471b0d6ed2a1688f09630b0e399dde answers_sha256=8f7c06f02db98fc5e388e3da6ccacc504dba1f65b9ee108a6c9f1abca7d2c79b unknown_commands=0
2026-12-03 12:14:00 UTC  DONE  all conditions hold
```
