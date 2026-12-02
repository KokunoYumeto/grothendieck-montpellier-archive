# How the run worked: P83_02_83_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_02_83_012

Page: cote 83, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 08:38:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:36:26 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=15
2026-12-01 18:37:57 UTC  CROP  P01 P01_c01.jpg scan_box=709,150,891,296 size=700x562
2026-12-01 18:37:58 UTC  CROP  P01 P01_c02.jpg scan_box=890,150,1118,311 size=700x494
2026-12-01 18:37:58 UTC  CROP  P01 P01_c03.jpg scan_box=1118,151,1290,315 size=700x667
2026-12-01 18:37:59 UTC  CROP  P05 P05_c01.jpg scan_box=1311,527,1438,636 size=700x601
2026-12-01 18:38:00 UTC  CROP  P07 P07_c01.jpg scan_box=410,760,564,920 size=674x700
2026-12-01 18:38:01 UTC  CROP  P07 P07_c02.jpg scan_box=657,753,774,844 size=700x544
2026-12-01 18:38:02 UTC  CROP  P08 P08_c01.jpg scan_box=1151,963,1411,1131 size=700x452
2026-12-01 18:38:03 UTC  CROP  P09 P09_c01.jpg scan_box=291,1244,654,1368 size=700x239
2026-12-01 18:38:03 UTC  CROP  P09 P09_c02.jpg scan_box=841,1153,1252,1261 size=700x184
2026-12-01 18:38:05 UTC  CROP  P10 P10_c01.jpg scan_box=593,1386,789,1485 size=700x354
2026-12-01 18:38:05 UTC  CROP  P11 P11_c01.jpg scan_box=582,1579,933,1683 size=700x207
2026-12-01 18:38:06 UTC  CROP  P11 P11_c02.jpg scan_box=897,1490,1370,1640 size=700x222 on=G05
2026-12-01 18:38:07 UTC  CROP  P13 P13_c01.jpg scan_box=1155,1801,1311,1943 size=700x637
2026-12-01 18:38:07 UTC  CROP  P15 P15_c01.jpg scan_box=380,2022,567,2120 size=700x367
2026-12-01 18:38:08 UTC  CROP  P16 P16_c01.jpg scan_box=1015,2023,1277,2114 size=700x243
2026-12-01 18:38:10 UTC  CROP  P17 P17_c01.jpg scan_box=987,2153,1175,2315 size=700x603
2026-12-01 18:38:11 UTC  CROP  P17 P17_c02.jpg scan_box=375,2141,654,2339 size=700x497
2026-12-01 18:39:06 UTC  CROP  P16 P16_c02.jpg scan_box=599,2146,907,2258 size=700x255
2026-12-01 18:39:41 UTC  READINGS  places=12 letters=23 seen_sha256=d98bc41c05ad45ecef71d3252e5abd9bf77281dc1067cd7bebfa325d568b41bd
2026-12-01 18:42:40 UTC  APPLY  places=12 changed=8 page_sha256=b50f8dd134e2c1e34ad7e0c1cc479882ff6d9963b59e2facc852d5e5518ca07f answers_sha256=67eaa2ae8bd8a762ce51ffaf3b711e514705dc547139e5108a25e12469718736 unknown_commands=0
2026-12-01 18:42:40 UTC  DONE  all conditions hold
2026-12-02 08:38:49 UTC  APPLY  places=12 changed=9 page_sha256=c331cccfc1cf07ab5958d3421defee1de58427cfc1621119ff2bad6d4de15821 answers_sha256=67eaa2ae8bd8a762ce51ffaf3b711e514705dc547139e5108a25e12469718736 unknown_commands=0
2026-12-02 08:38:49 UTC  DONE  all conditions hold
```
