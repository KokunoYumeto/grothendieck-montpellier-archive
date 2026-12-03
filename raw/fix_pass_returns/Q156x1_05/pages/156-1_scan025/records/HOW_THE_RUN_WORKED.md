# How the run worked: Q156x1_05_156-1_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_05_156-1_025

Page: cote 156-1, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 19:48:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:39:46 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-03 19:41:47 UTC  CROP  P01 P01_c01.jpg scan_box=530,165,775,241 size=700x217
2026-12-03 19:41:47 UTC  CROP  P04 P04_c01.jpg scan_box=954,366,1010,438 size=544x700
2026-12-03 19:41:47 UTC  CROP  P04 P04_c02.jpg scan_box=1380,184,1429,244 size=572x700 on=G01
2026-12-03 19:41:47 UTC  CROP  P05 P05_c01.jpg scan_box=777,622,917,685 size=700x315
2026-12-03 19:41:47 UTC  CROP  P06 P06_c01.jpg scan_box=709,772,771,841 size=629x700
2026-12-03 19:41:47 UTC  CROP  P07 P07_c01.jpg scan_box=816,875,883,945 size=670x700
2026-12-03 19:41:48 UTC  CROP  P08 P08_c01.jpg scan_box=1201,820,1357,927 size=700x480
2026-12-03 19:41:48 UTC  CROP  P10 P10_c01.jpg scan_box=1292,1124,1504,1249 size=700x413 on=G03
2026-12-03 19:41:48 UTC  CROP  P11 P11_c01.jpg scan_box=400,1258,1053,1421 size=700x175 on=G03
2026-12-03 19:41:48 UTC  CROP  P12 P12_c01.jpg scan_box=157,1388,425,1513 size=700x326 on=M01
2026-12-03 19:41:48 UTC  CROP  P14 P14_c01.jpg scan_box=1038,1285,1337,1431 size=700x342
2026-12-03 19:41:48 UTC  CROP  P15 P15_c01.jpg scan_box=1017,1539,1104,1655 size=525x700
2026-12-03 19:41:48 UTC  CROP  P16 P16_c01.jpg scan_box=1374,1611,1594,1726 size=700x366
2026-12-03 19:41:49 UTC  CROP  P18 P18_c01.jpg scan_box=871,1738,1139,1860 size=700x319
2026-12-03 19:41:49 UTC  CROP  P19 P19_c01.jpg scan_box=1052,1847,1460,2156 size=700x530
2026-12-03 19:41:49 UTC  CROP  P21 P21_c01.jpg scan_box=34,1096,346,1440 size=635x700
2026-12-03 19:42:48 UTC  READINGS  places=16 letters=31 seen_sha256=ad2c7d6d17eeecd13a0c678563e1d24efe2b4f784795a78297e2b2c9ae60bb17
2026-12-03 19:46:09 UTC  CROP  P20 P20_c01.jpg scan_box=19,1082,410,1425 size=700x614 on=page.jpg
2026-12-03 19:46:58 UTC  CROP  X01 X01_c01.jpg scan_box=1370,247,1529,360 size=700x497 on=G01
2026-12-03 19:47:59 UTC  APPLY-STOPPED  rows P10 and P21 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:48:35 UTC  APPLY-STOPPED  rows P10 and P21 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:48:37 UTC  APPLY  places=16 changed=5 page_sha256=18b14da5df2d2ebda0d2c3fb2b974c8da5aebdcf4503af462ebdbd7edc5bcf63 answers_sha256=cbf12fa3f40a390baba4eba6a435816645d491d41d9dc62ff4cdae77dcb7b328 unknown_commands=0
2026-12-03 19:48:37 UTC  DONE  all conditions hold
```
