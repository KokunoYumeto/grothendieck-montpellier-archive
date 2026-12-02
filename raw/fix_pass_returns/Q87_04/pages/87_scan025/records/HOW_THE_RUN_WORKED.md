# How the run worked: Q87_04_87_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_04_87_025

Page: cote 87, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:08 UTC.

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
| a letter | 3 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 7 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:57 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-02 12:56:25 UTC  CROP  P02 P02_c01.jpg scan_box=737,54,990,155 size=700x279
2026-12-02 12:56:26 UTC  CROP  P05 P05_c01.jpg scan_box=975,368,1069,442 size=700x551
2026-12-02 12:56:26 UTC  CROP  P06 P06_c01.jpg scan_box=1174,464,1379,536 size=700x246
2026-12-02 12:56:26 UTC  CROP  P07 P07_c01.jpg scan_box=264,565,450,664 size=700x373
2026-12-02 12:56:26 UTC  CROP  P12 P12_c01.jpg scan_box=1204,806,1647,889 size=700x131
2026-12-02 12:56:27 UTC  CROP  P13 P13_c01.jpg scan_box=347,990,419,1072 size=615x700 on=G03
2026-12-02 12:56:27 UTC  CROP  P14 P14_c01.jpg scan_box=438,991,573,1075 size=700x436 on=G03
2026-12-02 12:56:27 UTC  CROP  P15 P15_c01.jpg scan_box=1379,900,1665,984 size=700x206
2026-12-02 12:56:27 UTC  CROP  P15 P15_c02.jpg scan_box=1161,999,1286,1064 size=700x364
2026-12-02 12:56:27 UTC  CROP  P16 P16_c01.jpg scan_box=522,1113,1120,1198 size=700x99
2026-12-02 12:56:28 UTC  CROP  P17 P17_c01.jpg scan_box=564,1200,784,1291 size=700x290
2026-12-02 12:56:28 UTC  CROP  P17 P17_c02.jpg scan_box=980,1203,1219,1291 size=700x258
2026-12-02 12:56:28 UTC  CROP  P19 P19_c01.jpg scan_box=1105,2142,1384,2226 size=700x211
2026-12-02 12:56:28 UTC  CROP  P20 P20_c01.jpg scan_box=1499,2221,1616,2293 size=700x431
2026-12-02 12:56:28 UTC  CROP  P21 P21_c01.jpg scan_box=950,2282,1131,2341 size=700x228
2026-12-02 12:58:57 UTC  READINGS  places=13 letters=24 seen_sha256=03ed3f4fcd097a7c5755e20bc06e1f95163ff16f27480f430c6a0f58f5fb7977
2026-12-02 13:02:27 UTC  CROP  P18 P18_c01.jpg scan_box=490,1295,775,1399 size=700x255
2026-12-02 13:04:39 UTC  APPLY  places=13 changed=4 page_sha256=353a0adb3c02dee6bced11060201298438ce507626c74fc04ea8b25f5e265bce answers_sha256=ba3db13e85c4a84489d2c553a5bd4a9b9ac04518e7878028bd7986b4225bc724 unknown_commands=0
2026-12-02 13:04:39 UTC  DONE  all conditions hold
2026-12-02 13:11:08 UTC  DONE  all conditions hold
```
