# How the run worked: Q142s_05_142_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_05_142_035

Page: cote 142, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: P09 (none (G02 x0.80)).

## The log

```
2026-12-02 15:53:26 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-02 15:54:18 UTC  CROP  P01 P01_c01.jpg scan_box=1461,84,1594,160 size=700x400
2026-12-02 15:54:18 UTC  CROP  P02 P02_c01.jpg scan_box=540,154,756,255 size=700x327
2026-12-02 15:54:18 UTC  CROP  P02 P02_c02.jpg scan_box=750,149,1003,255 size=700x293
2026-12-02 15:54:18 UTC  CROP  X01 X01_c01.jpg scan_box=1018,315,1192,417 size=700x410 on=G01
2026-12-02 15:54:18 UTC  CROP  X02 X02_c01.jpg scan_box=875,876,1115,1011 size=700x394 on=G02
2026-12-02 15:54:18 UTC  CROP  P10 P10_c01.jpg scan_box=1090,1237,1602,1348 size=700x152
2026-12-02 15:54:19 UTC  CROP  P10 P10_c02.jpg scan_box=1100,1343,1608,1556 size=700x294
2026-12-02 15:54:19 UTC  CROP  P11 P11_c01.jpg scan_box=587,1664,1132,1837 size=700x222 on=G04
2026-12-02 15:54:19 UTC  CROP  P11 P11_c02.jpg scan_box=683,1881,1069,1979 size=700x178 on=G04
2026-12-02 15:54:19 UTC  CROP  P12 P12_c01.jpg scan_box=318,1859,1282,2025 size=700x121 on=G03
2026-12-02 15:54:19 UTC  CROP  P13 P13_c01.jpg scan_box=666,2036,776,2104 size=700x433
2026-12-02 15:54:19 UTC  CROP  P14 P14_c01.jpg scan_box=802,2009,892,2092 size=700x646
2026-12-02 15:54:20 UTC  CROP  P15 P15_c01.jpg scan_box=655,2076,942,2200 size=700x302
2026-12-02 15:54:20 UTC  CROP  P16 P16_c01.jpg scan_box=920,2053,1060,2147 size=700x470
2026-12-02 15:54:20 UTC  CROP  P20 P20_c01.jpg scan_box=732,2206,1312,2307 size=700x122
2026-12-02 15:54:20 UTC  CROP  P20 P20_c02.jpg scan_box=734,2261,1036,2335 size=700x172
2026-12-02 15:56:00 UTC  READINGS  places=13 letters=13 seen_sha256=65ab098008287ed4ec52dad62d504b3510a1f3f1211597416a86554374835940
2026-12-02 15:57:26 UTC  CROP  P11 P11_c03.jpg scan_box=1127,1779,1360,1876 size=700x291 on=G04
2026-12-02 15:57:26 UTC  CROP  P07 P07_c01.jpg scan_box=1410,731,1506,817 size=700x627 on=G02
2026-12-02 16:00:07 UTC  CROP  X03 X03_c01.jpg scan_box=625,544,1047,742 size=700x328 on=G02
2026-12-02 16:00:07 UTC  CROP  X04 X04_c01.jpg scan_box=1393,1546,1479,1676 size=463x700 on=G03
2026-12-02 16:00:07 UTC  CROP  X05 X05_c01.jpg scan_box=449,2188,670,2281 size=700x295 on=G04
2026-12-02 16:02:04 UTC  APPLY  places=13 changed=14 page_sha256=e20b09e4bcc243f0969667cc6428ab2f9192ae4ff49305a7f676485613f17128 answers_sha256=07700f8d29424dd31d7b77c461433fde48b36a3855ba8cee30aaaf90e9aca352 unknown_commands=0
2026-12-02 16:02:04 UTC  DONE  all conditions hold
```
