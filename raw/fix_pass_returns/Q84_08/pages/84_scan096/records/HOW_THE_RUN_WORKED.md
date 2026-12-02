# How the run worked: Q84_08_84_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_08_84_096

Page: cote 84, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:31 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=19
2026-12-02 11:54:15 UTC  CROP  P01 P01_c01.jpg scan_box=856,207,1207,312 size=700x209
2026-12-02 11:54:15 UTC  CROP  P01 P01_c02.jpg scan_box=1276,214,1562,314 size=700x245
2026-12-02 11:54:15 UTC  CROP  P02 P02_c01.jpg scan_box=933,295,1420,399 size=700x149
2026-12-02 11:54:15 UTC  CROP  P03 P03_c01.jpg scan_box=697,405,992,502 size=700x230
2026-12-02 11:54:16 UTC  CROP  P04 P04_c01.jpg scan_box=967,501,1183,614 size=700x366
2026-12-02 11:54:16 UTC  CROP  P05 P05_c01.jpg scan_box=248,646,413,725 size=700x335
2026-12-02 11:54:16 UTC  CROP  P06 P06_c01.jpg scan_box=997,620,1299,719 size=700x229
2026-12-02 11:54:16 UTC  CROP  P07 P07_c01.jpg scan_box=229,757,390,859 size=700x443
2026-12-02 11:54:16 UTC  CROP  P08 P08_c01.jpg scan_box=1225,734,1640,827 size=700x157 on=G02
2026-12-02 11:54:17 UTC  CROP  P09 P09_c01.jpg scan_box=1488,835,1643,915 size=700x361
2026-12-02 11:54:17 UTC  CROP  P11 P11_c01.jpg scan_box=1072,1147,1345,1238 size=700x233
2026-12-02 11:54:17 UTC  CROP  P12 P12_c01.jpg scan_box=1382,1158,1610,1238 size=700x246
2026-12-02 11:54:17 UTC  CROP  P14 P14_c01.jpg scan_box=600,1352,794,1442 size=700x325
2026-12-02 11:54:17 UTC  CROP  P14 P14_c02.jpg scan_box=874,1342,1122,1489 size=700x415
2026-12-02 11:54:18 UTC  CROP  P15 P15_c01.jpg scan_box=435,1608,1004,1713 size=700x129
2026-12-02 11:54:18 UTC  CROP  P16 P16_c01.jpg scan_box=411,1813,740,1918 size=700x223
2026-12-02 11:54:18 UTC  CROP  P16 P16_c02.jpg scan_box=745,1791,950,1900 size=700x372
2026-12-02 11:54:18 UTC  CROP  P17 P17_c01.jpg scan_box=225,1923,491,2007 size=700x221
2026-12-02 11:54:18 UTC  CROP  P18 P18_c01.jpg scan_box=848,1886,1414,1978 size=700x114 on=G05
2026-12-02 11:54:19 UTC  CROP  P19 P19_c01.jpg scan_box=861,2089,1292,2201 size=700x182
2026-12-02 11:56:32 UTC  READINGS  places=17 letters=33 seen_sha256=d7d436d0dcac4550438fd0eb60f6deca0ccfdb159f4d57b4436d18cdd65d2a04
2026-12-02 11:58:44 UTC  CROP  X01 X01_c01.jpg scan_box=431,2012,1123,2128 size=700x117 on=G05
2026-12-02 11:58:44 UTC  CROP  X02 X02_c01.jpg scan_box=1438,306,1569,383 size=700x411 on=G01
2026-12-02 12:01:12 UTC  APPLY  places=17 changed=10 page_sha256=696784e7a8184d6798ac1fe106c64742ff4be2c74ea8584d48aa417541d91f8f answers_sha256=521d455f8126c3b08d18a041800b33a4cac9109756fcc9dfa4aa3b95d027590b unknown_commands=0
2026-12-02 12:01:12 UTC  DONE  all conditions hold
2026-12-02 12:05:23 UTC  DONE  all conditions hold
```
