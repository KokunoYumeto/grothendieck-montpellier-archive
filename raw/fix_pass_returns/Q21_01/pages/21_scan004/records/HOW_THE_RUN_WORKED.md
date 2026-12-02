# How the run worked: Q21_01_21_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_01_21_004

Page: cote 21, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 08:57:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:41 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=68
2026-12-02 08:18:40 UTC  CROP  P02 P02_c01.jpg scan_box=1209,248,1267,293 size=700x543
2026-12-02 08:18:40 UTC  CROP  P03 P03_c01.jpg scan_box=1370,251,1460,311 size=700x467
2026-12-02 08:18:40 UTC  CROP  P04 P04_c01.jpg scan_box=443,378,541,429 size=700x364
2026-12-02 08:18:40 UTC  CROP  P09 P09_c01.jpg scan_box=294,470,483,535 size=700x241
2026-12-02 08:18:41 UTC  CROP  P11 P11_c01.jpg scan_box=1448,481,1505,525 size=700x540
2026-12-02 08:18:41 UTC  CROP  P14 P14_c01.jpg scan_box=898,592,980,639 size=700x401
2026-12-02 08:18:41 UTC  CROP  P20 P20_c01.jpg scan_box=474,750,585,806 size=700x353
2026-12-02 08:18:41 UTC  CROP  P24 P24_c01.jpg scan_box=1436,834,1676,914 size=700x233
2026-12-02 08:18:41 UTC  CROP  P28 P28_c01.jpg scan_box=1062,978,1166,1024 size=700x310
2026-12-02 08:18:41 UTC  CROP  P31 P31_c01.jpg scan_box=436,1149,514,1212 size=700x565
2026-12-02 08:18:42 UTC  CROP  P38 P38_c01.jpg scan_box=1090,1258,1165,1306 size=700x448
2026-12-02 08:18:42 UTC  CROP  P44 P44_c01.jpg scan_box=734,1492,821,1542 size=700x402
2026-12-02 08:18:42 UTC  CROP  P45 P45_c01.jpg scan_box=436,1614,529,1667 size=700x399
2026-12-02 08:18:42 UTC  CROP  P48 P48_c01.jpg scan_box=1108,1609,1239,1662 size=700x283
2026-12-02 08:18:42 UTC  CROP  P52 P52_c01.jpg scan_box=586,1705,703,1787 size=700x491
2026-12-02 08:18:42 UTC  CROP  P56 P56_c01.jpg scan_box=1162,1771,1237,1824 size=700x495
2026-12-02 08:18:43 UTC  CROP  P60 P60_c01.jpg scan_box=735,1944,809,1997 size=700x501
2026-12-02 08:18:43 UTC  CROP  P63 P63_c01.jpg scan_box=224,2005,317,2056 size=700x384
2026-12-02 08:18:43 UTC  CROP  P66 P66_c01.jpg scan_box=1228,2064,1321,2107 size=700x324
2026-12-02 08:18:43 UTC  CROP  P68 P68_c01.jpg scan_box=1596,2109,1687,2158 size=700x377
2026-12-02 08:19:50 UTC  READINGS  places=21 letters=40 seen_sha256=9682bfaf506dd89151fcf2b6bd5c6d7471974ab06032d0d98584cede7996f9cd
2026-12-02 08:26:22 UTC  CROP  P54 P54_c01.jpg scan_box=220,1775,376,1833 size=700x260
2026-12-02 08:26:22 UTC  CROP  P58 P58_c01.jpg scan_box=222,1832,322,1889 size=700x399 on=G06
2026-12-02 08:26:22 UTC  CROP  X01 X01_c01.jpg scan_box=975,643,1086,689 size=700x290 on=G03
2026-12-02 08:28:21 UTC  APPLY  places=21 changed=9 page_sha256=50f8f73b68ecf086792e4e47442ca12a6f3bbed245cdd3fae0e7d7018df96e5a answers_sha256=dd5762f9fc6db9a92a93e9b128c9d66898b46d7dce7265bf8a2bf3ce5f362ae5 unknown_commands=0
2026-12-02 08:28:21 UTC  DONE  all conditions hold
2026-12-02 08:57:15 UTC  DONE  all conditions hold
```
