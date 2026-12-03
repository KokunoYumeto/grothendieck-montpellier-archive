# How the run worked: Q157x2_17_157-2_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_17_157-2_086

Page: cote 157-2, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:45 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=20
2026-12-03 15:46:45 UTC  CROP  P02 P02_c01.jpg scan_box=258,205,427,297 size=700x381
2026-12-03 15:46:46 UTC  CROP  P03 P03_c01.jpg scan_box=834,321,1033,381 size=700x211
2026-12-03 15:46:46 UTC  CROP  P05 P05_c01.jpg scan_box=793,421,918,470 size=700x274
2026-12-03 15:46:46 UTC  CROP  P06 P06_c01.jpg scan_box=737,463,1094,571 size=700x212
2026-12-03 15:46:46 UTC  CROP  P06 P06_c02.jpg scan_box=1342,347,1651,499 size=700x344
2026-12-03 15:46:46 UTC  CROP  P07 P07_c01.jpg scan_box=734,667,1092,773 size=700x207
2026-12-03 15:46:47 UTC  CROP  P09 P09_c01.jpg scan_box=420,973,646,1076 size=700x319
2026-12-03 15:46:47 UTC  CROP  P10 P10_c01.jpg scan_box=1353,909,1476,991 size=700x467
2026-12-03 15:46:47 UTC  CROP  P12 P12_c01.jpg scan_box=539,1048,820,1157 size=700x272
2026-12-03 15:46:48 UTC  CROP  P16 P16_c01.jpg scan_box=262,1286,511,1358 size=700x202
2026-12-03 15:46:48 UTC  CROP  P20 P20_c01.jpg scan_box=814,2010,906,2081 size=700x540
2026-12-03 15:46:48 UTC  CROP  P20 P20_c02.jpg scan_box=783,2204,952,2349 size=700x601
2026-12-03 15:46:48 UTC  CROP  P20 P20_c03.jpg scan_box=904,2135,1074,2251 size=700x478
2026-12-03 15:48:56 UTC  READINGS  places=10 letters=10 seen_sha256=ec3a5605d067a091ef7d1a5e72e1bf9398eaa06ac22750f8e7d29cb327d25702
2026-12-03 15:50:10 UTC  CROP  P20 P20_c04.jpg scan_box=973,2214,1077,2297 size=700x559
2026-12-03 15:50:10 UTC  CROP  X01 X01_c01.jpg scan_box=837,326,918,367 size=700x354 on=G01
2026-12-03 15:52:04 UTC  APPLY  places=10 changed=10 page_sha256=3d0b05675b6705e4f3ce9cf190c8e13c9f43ee506056a7550bb87a7ad5ac851d answers_sha256=d40d88affec6a53964776c37f68721abb199fb92f037e9f3e3fc9f205e61e170 unknown_commands=0
2026-12-03 15:52:04 UTC  DONE  all conditions hold
2026-12-03 16:01:24 UTC  DONE  all conditions hold
```
