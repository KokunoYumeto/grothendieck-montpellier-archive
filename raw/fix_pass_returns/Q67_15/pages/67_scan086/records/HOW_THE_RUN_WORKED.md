# How the run worked: Q67_15_67_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_15_67_086

Page: cote 67, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:00 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=32
2026-12-02 11:56:15 UTC  CROP  P01 P01_c01.jpg scan_box=829,145,991,234 size=700x385
2026-12-02 11:56:16 UTC  CROP  P02 P02_c01.jpg scan_box=797,241,1315,355 size=700x154
2026-12-02 11:56:16 UTC  CROP  P02 P02_c02.jpg scan_box=806,313,1115,423 size=700x249
2026-12-02 11:56:16 UTC  CROP  P03 P03_c01.jpg scan_box=362,444,494,527 size=700x440
2026-12-02 11:56:16 UTC  CROP  P04 P04_c01.jpg scan_box=800,413,1098,501 size=700x207
2026-12-02 11:56:16 UTC  CROP  P05 P05_c01.jpg scan_box=1224,586,1621,691 size=700x185
2026-12-02 11:56:17 UTC  CROP  P06 P06_c01.jpg scan_box=575,761,701,868 size=700x594
2026-12-02 11:56:17 UTC  CROP  P07 P07_c01.jpg scan_box=1249,744,1571,855 size=700x241
2026-12-02 11:56:17 UTC  CROP  P09 P09_c01.jpg scan_box=272,1011,611,1139 size=700x264
2026-12-02 11:56:17 UTC  CROP  P12 P12_c01.jpg scan_box=540,1272,1002,1374 size=700x155
2026-12-02 11:56:17 UTC  CROP  P13 P13_c01.jpg scan_box=1525,1224,1661,1347 size=700x633
2026-12-02 11:56:18 UTC  CROP  P14 P14_c01.jpg scan_box=1660,1242,1795,1328 size=700x446
2026-12-02 11:56:18 UTC  CROP  P15 P15_c01.jpg scan_box=905,1369,1306,1475 size=700x185
2026-12-02 11:56:18 UTC  CROP  P17 P17_c01.jpg scan_box=510,1500,876,1637 size=700x262
2026-12-02 11:56:18 UTC  CROP  P19 P19_c01.jpg scan_box=666,1646,1104,1834 size=700x300
2026-12-02 11:56:18 UTC  CROP  P19 P19_c02.jpg scan_box=1099,1680,1757,1811 size=700x139
2026-12-02 11:56:19 UTC  CROP  P20 P20_c01.jpg scan_box=690,1896,1372,2000 size=700x107
2026-12-02 11:56:19 UTC  CROP  P21 P21_c01.jpg scan_box=1458,1942,1928,2010 size=700x101
2026-12-02 11:56:19 UTC  CROP  P23 P23_c01.jpg scan_box=226,2352,420,2437 size=700x307
2026-12-02 11:56:19 UTC  CROP  P24 P24_c01.jpg scan_box=1253,2337,1474,2431 size=700x298
2026-12-02 11:56:19 UTC  CROP  P27 P27_c01.jpg scan_box=378,2420,582,2547 size=700x436
2026-12-02 11:56:20 UTC  CROP  P30 P30_c01.jpg scan_box=1028,2665,1320,2762 size=700x233
2026-12-02 11:56:20 UTC  CROP  P31 P31_c01.jpg scan_box=1762,2683,2038,2750 size=700x170
2026-12-02 11:56:20 UTC  CROP  P33 P33_c01.jpg scan_box=92,1843,591,2200 size=700x501 on=M01
2026-12-02 11:56:20 UTC  CROP  P33 P33_c02.jpg scan_box=78,2451,530,2892 size=700x683 on=M01
2026-12-02 11:57:06 UTC  CROP  P32 P32_c01.jpg scan_box=1902,2677,2057,2776 size=700x447 on=G06
2026-12-02 11:57:06 UTC  CROP  X01 X01_c01.jpg scan_box=1507,1156,1634,1248 size=700x507 on=G02
2026-12-02 11:58:44 UTC  READINGS  places=23 letters=44 seen_sha256=96d67378b77c9daa331ee23c518d88200c56708908a7968883f3c083a55ef5aa
2026-12-02 12:01:32 UTC  CROP  X02 X02_c01.jpg scan_box=1281,1152,1512,1251 size=700x300 on=G02
2026-12-02 12:01:32 UTC  CROP  X03 X03_c01.jpg scan_box=1296,1255,1517,1319 size=700x203 on=G02
2026-12-02 12:02:11 UTC  CROP  X04 X04_c01.jpg scan_box=1517,2338,1605,2419 size=700x644 on=G05
2026-12-02 12:04:35 UTC  APPLY  places=23 changed=15 page_sha256=9ee7ad415fef7c62055b652ab5020068d1fe559ec96c61082d35dc3e5d5c8ec9 answers_sha256=b8e4b5b74eca8f86f294cabf8abefaf31e0bea0587485a32b877a22a5765afc5 unknown_commands=0
2026-12-02 12:04:35 UTC  DONE  all conditions hold
2026-12-02 12:07:32 UTC  DONE  all conditions hold
```
