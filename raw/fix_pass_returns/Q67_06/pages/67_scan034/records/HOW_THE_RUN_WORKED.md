# How the run worked: Q67_06_67_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_06_67_034

Page: cote 67, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:33 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=29
2026-12-02 11:31:02 UTC  CROP  P02 P02_c01.jpg scan_box=648,216,846,301 size=700x301
2026-12-02 11:31:02 UTC  CROP  P03 P03_c01.jpg scan_box=417,410,513,487 size=700x561
2026-12-02 11:31:02 UTC  CROP  P06 P06_c01.jpg scan_box=1022,910,1178,1004 size=700x422
2026-12-02 11:31:02 UTC  CROP  P09 P09_c01.jpg scan_box=1278,1186,1405,1304 size=700x650
2026-12-02 11:31:03 UTC  CROP  P10 P10_c01.jpg scan_box=1596,1205,1853,1314 size=700x297
2026-12-02 11:31:03 UTC  CROP  P12 P12_c01.jpg scan_box=238,1543,359,1658 size=700x665
2026-12-02 11:31:03 UTC  CROP  P13 P13_c01.jpg scan_box=1177,1527,1274,1614 size=700x628
2026-12-02 11:31:03 UTC  CROP  P16 P16_c01.jpg scan_box=691,1930,1012,2037 size=700x233
2026-12-02 11:31:03 UTC  CROP  P18 P18_c01.jpg scan_box=231,2085,501,2177 size=700x239
2026-12-02 11:31:03 UTC  CROP  P19 P19_c01.jpg scan_box=1145,1996,1334,2122 size=700x467
2026-12-02 11:31:04 UTC  CROP  P20 P20_c01.jpg scan_box=587,2179,939,2302 size=700x245
2026-12-02 11:31:04 UTC  CROP  P20 P20_c02.jpg scan_box=987,2161,1332,2298 size=700x278
2026-12-02 11:31:04 UTC  CROP  P21 P21_c01.jpg scan_box=230,2451,628,2546 size=700x167
2026-12-02 11:31:04 UTC  CROP  P21 P21_c02.jpg scan_box=628,2441,1132,2625 size=700x256
2026-12-02 11:31:04 UTC  CROP  P22 P22_c01.jpg scan_box=861,2564,1153,2699 size=700x324
2026-12-02 11:31:04 UTC  CROP  P23 P23_c01.jpg scan_box=1633,2598,1822,2734 size=700x504
2026-12-02 11:31:05 UTC  CROP  P24 P24_c01.jpg scan_box=374,2697,727,2800 size=700x204
2026-12-02 11:31:05 UTC  CROP  P25 P25_c01.jpg scan_box=1567,2728,1879,2823 size=700x213
2026-12-02 11:31:05 UTC  CROP  P28 P28_c01.jpg scan_box=438,2843,798,2942 size=700x192
2026-12-02 11:31:05 UTC  CROP  P29 P29_c01.jpg scan_box=1603,2852,1751,2929 size=700x364
2026-12-02 11:31:05 UTC  CROP  P31 P31_c01.jpg scan_box=1830,1567,2210,1818 size=700x462 on=G04
2026-12-02 11:32:22 UTC  READINGS  places=19 letters=37 seen_sha256=858bcb73d323fb2ea7e303e4ffe364cb18fec5890a24ebd93e5d296cd6d9b122
2026-12-02 11:33:47 UTC  CROP  P13 P13_c02.jpg scan_box=955,1521,1174,1612 size=700x291
2026-12-02 11:33:47 UTC  CROP  X01 X01_c01.jpg scan_box=988,1137,1317,1299 size=700x345 on=G03
2026-12-02 11:36:52 UTC  APPLY  places=19 changed=11 page_sha256=a8b87d5355575e1407dbebe9a947d4033d7a02c768983a237ae458256c5f1005 answers_sha256=50c3461ca15dd3d7581a0cea22da4e11487860c491cce127c75e65c99f38a7e1 unknown_commands=0
2026-12-02 11:36:52 UTC  DONE  all conditions hold
2026-12-02 12:06:37 UTC  CROP  X02 X02_c01.jpg scan_box=1853,2574,2175,2938 size=619x700 on=page.jpg
2026-12-02 12:08:07 UTC  APPLY  places=19 changed=12 page_sha256=110a09d79fe1d6dec42c335bffadb4d31a05270389992150e8bbef28af0f2462 answers_sha256=50c3461ca15dd3d7581a0cea22da4e11487860c491cce127c75e65c99f38a7e1 unknown_commands=0
2026-12-02 12:08:07 UTC  DONE  all conditions hold
2026-12-02 12:14:12 UTC  DONE  all conditions hold
```
