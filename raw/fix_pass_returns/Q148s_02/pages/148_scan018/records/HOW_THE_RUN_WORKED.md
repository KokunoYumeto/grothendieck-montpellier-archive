# How the run worked: Q148s_02_148_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_02_148_018

Page: cote 148, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:38:25 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=9
2026-12-02 15:40:25 UTC  CROP  P01 P01_c01.jpg scan_box=974,454,1366,632 size=700x318
2026-12-02 15:40:26 UTC  CROP  P02 P02_c01.jpg scan_box=1139,978,1361,1032 size=700x170
2026-12-02 15:40:26 UTC  CROP  P03 P03_c01.jpg scan_box=1374,978,1510,1050 size=700x371
2026-12-02 15:40:27 UTC  CROP  P06 P06_c01.jpg scan_box=1197,1189,1430,1267 size=700x234
2026-12-02 15:40:27 UTC  CROP  P08 P08_c01.jpg scan_box=1431,1359,1528,1411 size=700x375
2026-12-02 15:40:28 UTC  CROP  P09 P09_c01.jpg scan_box=1301,1736,1500,1810 size=700x260
2026-12-02 15:40:28 UTC  CROP  P10 P10_c01.jpg scan_box=1231,188,1513,384 size=700x487 on=page.jpg
2026-12-02 15:40:28 UTC  CROP  P11 P11_c01.jpg scan_box=1175,694,1494,886 size=700x421
2026-12-02 15:40:29 UTC  CROP  P14 P14_c01.jpg scan_box=36,1326,407,1652 size=700x615 on=page.jpg
2026-12-02 15:40:29 UTC  CROP  P15 P15_c01.jpg scan_box=846,1482,1513,1682 size=700x210 on=page.jpg
2026-12-02 15:40:30 UTC  CROP  P16 P16_c01.jpg scan_box=610,2010,1520,2221 size=700x162 on=page.jpg
2026-12-02 15:41:37 UTC  CROP  P12 P12_c01.jpg scan_box=1189,765,1494,888 size=700x282 on=M01
2026-12-02 15:41:37 UTC  CROP  P14 P14_c02.jpg scan_box=1104,1097,1516,1170 size=700x124 on=G02
2026-12-02 15:41:38 UTC  CROP  P06 P06_c02.jpg scan_box=990,1195,1425,1269 size=700x119 on=G02
2026-12-02 15:42:42 UTC  READINGS  places=12 letters=14 seen_sha256=86f41fede8d9671c5e32c22b21608c1c96433ae5b22887edf4b6604f8acbb946
2026-12-02 15:44:30 UTC  CROP  P15 P15_c02.jpg scan_box=689,940,855,1048 size=700x455 on=G02
2026-12-02 15:46:56 UTC  APPLY  places=12 changed=11 page_sha256=0b43484e968380ce2ccd0786392a97f95890def8872692f5fa416ffb04f563dc answers_sha256=7ba2fc469a257b7f6157cd6de7a9e2c0790ff33b85665bca31049a946182b6a3 unknown_commands=7
2026-12-02 15:46:56 UTC  DONE  all conditions hold
2026-12-02 15:49:13 UTC  DONE  all conditions hold
```
