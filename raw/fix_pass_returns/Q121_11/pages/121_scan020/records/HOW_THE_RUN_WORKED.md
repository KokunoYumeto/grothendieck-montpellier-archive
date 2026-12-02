# How the run worked: Q121_11_121_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_11_121_020

Page: cote 121, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:34:52 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-02 09:36:06 UTC  CROP  P02 P02_c01.jpg scan_box=818,479,928,557 size=700x496
2026-12-02 09:36:06 UTC  CROP  P03 P03_c01.jpg scan_box=858,572,1045,687 size=700x430
2026-12-02 09:36:06 UTC  CROP  P04 P04_c01.jpg scan_box=1050,613,1200,710 size=700x453
2026-12-02 09:36:06 UTC  CROP  P05 P05_c01.jpg scan_box=1448,707,1628,789 size=700x319
2026-12-02 09:36:06 UTC  CROP  P05 P05_c02.jpg scan_box=242,771,969,892 size=700x117
2026-12-02 09:36:07 UTC  CROP  P09 P09_c01.jpg scan_box=554,1265,645,1362 size=657x700
2026-12-02 09:36:07 UTC  CROP  P10 P10_c01.jpg scan_box=261,1366,459,1472 size=700x375
2026-12-02 09:36:07 UTC  CROP  P11 P11_c01.jpg scan_box=531,1352,749,1479 size=700x408
2026-12-02 09:36:07 UTC  CROP  P13 P13_c01.jpg scan_box=1285,1364,1370,1462 size=607x700
2026-12-02 09:36:07 UTC  CROP  P14 P14_c01.jpg scan_box=694,1492,1185,1591 size=700x141
2026-12-02 09:36:07 UTC  CROP  P15 P15_c01.jpg scan_box=1090,1605,1256,1675 size=700x295
2026-12-02 09:36:08 UTC  CROP  P16 P16_c01.jpg scan_box=1471,1584,1579,1680 size=700x622
2026-12-02 09:36:08 UTC  CROP  P18 P18_c01.jpg scan_box=278,1901,503,2014 size=700x352
2026-12-02 09:37:00 UTC  READINGS  places=11 letters=22 seen_sha256=3340890c018e97778c269c7c235e51384f6faf8197b50aebf084d718540ca6b4
2026-12-02 09:38:44 UTC  APPLY  places=11 changed=0 page_sha256=26f24c74b0e86f7b7a1abc7be065d511a7c5f01fc4158a02517df5d95d16fd7e answers_sha256=c4cfa1786d0de0d87bef48a56db3a3e344e441c587cacde08868ca6654fced16 unknown_commands=0
2026-12-02 09:38:44 UTC  DONE  all conditions hold
2026-12-02 09:51:21 UTC  DONE  all conditions hold
```
