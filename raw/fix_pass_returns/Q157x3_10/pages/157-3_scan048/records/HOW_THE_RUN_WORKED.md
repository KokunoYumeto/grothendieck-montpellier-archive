# How the run worked: Q157x3_10_157-3_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_10_157-3_048

Page: cote 157-3, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 16:52:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 8 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:48:53 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 16:49:32 UTC  CROP  P01 P01_c01.jpg scan_box=457,224,627,293 size=700x284
2026-12-03 16:49:33 UTC  CROP  P02 P02_c01.jpg scan_box=1019,297,1072,371 size=501x700
2026-12-03 16:49:33 UTC  CROP  P04 P04_c01.jpg scan_box=573,1004,944,1117 size=700x213
2026-12-03 16:49:33 UTC  CROP  P06 P06_c01.jpg scan_box=426,1207,674,1313 size=700x299
2026-12-03 16:49:33 UTC  CROP  P07 P07_c01.jpg scan_box=1305,1141,1401,1202 size=700x445
2026-12-03 16:49:33 UTC  CROP  P09 P09_c01.jpg scan_box=428,1663,534,1777 size=651x700
2026-12-03 16:49:34 UTC  CROP  P11 P11_c01.jpg scan_box=380,1774,463,1872 size=593x700
2026-12-03 16:49:34 UTC  CROP  P13 P13_c01.jpg scan_box=794,1873,970,1961 size=700x350
2026-12-03 16:49:34 UTC  CROP  P13 P13_c02.jpg scan_box=964,1853,1169,1933 size=700x273
2026-12-03 16:50:19 UTC  CROP  P04 P04_c02.jpg scan_box=717,1024,768,1089 size=549x700
2026-12-03 16:50:39 UTC  READINGS  places=8 letters=8 seen_sha256=765a1a0b4f7ca49dc1158d110cc768e2a4bc25045ae8600ba0b8f68a5404a86f
2026-12-03 16:51:33 UTC  CROP  X01 X01_c01.jpg scan_box=1109,208,1183,256 size=700x454 on=G01
2026-12-03 16:51:33 UTC  CROP  X02 X02_c01.jpg scan_box=1318,567,1475,665 size=700x437 on=G02
2026-12-03 16:52:20 UTC  APPLY  places=8 changed=9 page_sha256=692a182785f21dea425e63070a925b997255091e3c8e0fa49e34b1bd41cea0bb answers_sha256=d6c094644103c195625acf68584684ecb924b3a7acc653ecd73a2e2a3aa5ce36 unknown_commands=0
2026-12-03 16:52:20 UTC  DONE  all conditions hold
```
