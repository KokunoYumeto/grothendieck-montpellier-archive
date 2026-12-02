# How the run worked: Q23_15_23_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_15_23_012

Page: cote 23, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:00 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=14
2026-12-02 11:58:22 UTC  CROP  P01 P01_c01.jpg scan_box=230,64,592,146 size=700x159
2026-12-02 11:58:22 UTC  CROP  P02 P02_c01.jpg scan_box=519,209,901,383 size=700x319
2026-12-02 11:58:23 UTC  CROP  P02 P02_c02.jpg scan_box=898,216,1341,321 size=700x166
2026-12-02 11:58:23 UTC  CROP  P05 P05_c01.jpg scan_box=620,593,1114,710 size=700x166
2026-12-02 11:58:23 UTC  CROP  P06 P06_c01.jpg scan_box=606,969,1493,1133 size=700x129 on=page.jpg
2026-12-02 11:58:23 UTC  CROP  P07 P07_c01.jpg scan_box=1028,1457,1420,1574 size=700x209
2026-12-02 11:58:23 UTC  CROP  P07 P07_c02.jpg scan_box=1366,1448,1709,1559 size=700x227
2026-12-02 11:58:23 UTC  CROP  P08 P08_c01.jpg scan_box=1090,1614,1234,1692 size=700x379
2026-12-02 11:58:24 UTC  CROP  P11 P11_c01.jpg scan_box=1240,1721,1639,1807 size=700x151
2026-12-02 11:58:24 UTC  CROP  P15 P15_c01.jpg scan_box=1326,2181,1611,2237 size=700x138
2026-12-02 11:58:24 UTC  CROP  X01 X01_c01.jpg scan_box=651,389,807,469 size=700x359 on=G01
2026-12-02 12:00:01 UTC  CROP  P06 P06_c02.jpg scan_box=921,965,1105,1122 size=700x597 on=page.jpg
2026-12-02 12:00:02 UTC  CROP  P07 P07_c03.jpg scan_box=1360,1457,1593,1533 size=700x228
2026-12-02 12:00:27 UTC  READINGS  places=10 letters=20 seen_sha256=b4f03688a944b1924fbc1b05b3568f35bce181173ab38eb3cbd2c875c05bd575
2026-12-02 12:01:54 UTC  CROP  P08 P08_c02.jpg scan_box=995,1617,1343,1705 size=700x177
2026-12-02 12:03:45 UTC  APPLY  places=10 changed=6 page_sha256=d8af4b0d2fe705be4ad959571afa39e34aa0c8cbeb57ff45c0646334aafdfcb8 answers_sha256=1be0d1abd040bc81219ccb6c12b7762cd657757a1806bc205d153b8bfc1e33f9 unknown_commands=0
2026-12-02 12:03:46 UTC  DONE  all conditions hold
2026-12-02 12:17:15 UTC  DONE  all conditions hold
```
