# How the run worked: Q80_08_80_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_08_80_051

Page: cote 80, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:28 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=20
2026-12-02 12:01:42 UTC  CROP  P02 P02_c01.jpg scan_box=668,133,747,283 size=369x700
2026-12-02 12:01:42 UTC  CROP  P03 P03_c01.jpg scan_box=1150,150,1471,237 size=700x190
2026-12-02 12:01:42 UTC  CROP  P06 P06_c01.jpg scan_box=280,593,593,686 size=700x208
2026-12-02 12:01:42 UTC  CROP  P07 P07_c01.jpg scan_box=1087,551,1350,640 size=700x237
2026-12-02 12:01:42 UTC  CROP  P08 P08_c01.jpg scan_box=268,700,423,790 size=700x406
2026-12-02 12:01:43 UTC  CROP  P11 P11_c01.jpg scan_box=816,866,1080,985 size=700x316
2026-12-02 12:01:43 UTC  CROP  P12 P12_c01.jpg scan_box=1192,999,1306,1132 size=600x700
2026-12-02 12:01:43 UTC  CROP  P13 P13_c01.jpg scan_box=1090,1218,1586,1374 size=700x220
2026-12-02 12:01:43 UTC  CROP  P14 P14_c01.jpg scan_box=1309,1654,1474,1731 size=700x327
2026-12-02 12:01:44 UTC  CROP  P15 P15_c01.jpg scan_box=469,1929,804,2063 size=700x280
2026-12-02 12:01:44 UTC  CROP  P20 P20_c01.jpg scan_box=1033,2257,1225,2342 size=700x310
2026-12-02 12:01:44 UTC  CROP  P04 P04_c01.jpg scan_box=710,361,799,413 size=700x409
2026-12-02 12:01:44 UTC  CROP  P10 P10_c01.jpg scan_box=246,923,667,1012 size=700x148
2026-12-02 12:01:44 UTC  CROP  P16 P16_c01.jpg scan_box=1349,1887,1554,2020 size=700x454
2026-12-02 12:01:44 UTC  CROP  P18 P18_c01.jpg scan_box=487,2236,803,2310 size=700x164
2026-12-02 12:03:35 UTC  READINGS  places=15 letters=29 seen_sha256=b945900e198912fcf55c0d421f674ae2e055e42c6597e656f92ec2484e50fde5
2026-12-02 12:05:17 UTC  CROP  P14 P14_c02.jpg scan_box=625,1622,767,1716 size=700x463
2026-12-02 12:05:17 UTC  CROP  X01 X01_c01.jpg scan_box=702,241,1342,351 size=700x120 on=G01
2026-12-02 12:08:26 UTC  APPLY  places=15 changed=4 page_sha256=f563b1389ace8daf4b3f9b5fda698da8e6b81aeb575b284d277922ec8ac0f3c7 answers_sha256=da5499fe011ab154c1bc11a92389ca2870b610eb6ead09ab37faee5a738f2d56 unknown_commands=0
2026-12-02 12:08:26 UTC  DONE  all conditions hold
2026-12-02 12:10:47 UTC  DONE  all conditions hold
```
