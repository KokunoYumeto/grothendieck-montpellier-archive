# How the run worked: Q156x4s_08_156-4_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_08_156-4_070

Page: cote 156-4, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:53 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=8
2026-12-02 15:50:50 UTC  CROP  P02 P02_c01.jpg scan_box=1222,386,1524,464 size=700x181
2026-12-02 15:50:50 UTC  CROP  P04 P04_c01.jpg scan_box=482,490,592,576 size=700x547
2026-12-02 15:50:50 UTC  CROP  P05 P05_c01.jpg scan_box=497,521,810,611 size=700x201
2026-12-02 15:50:50 UTC  CROP  P06 P06_c01.jpg scan_box=1421,747,1577,831 size=700x377
2026-12-02 15:50:50 UTC  CROP  P07 P07_c01.jpg scan_box=632,857,1010,964 size=700x198
2026-12-02 15:50:51 UTC  CROP  P08 P08_c01.jpg scan_box=342,1151,694,1359 size=700x414 on=page.jpg
2026-12-02 15:50:51 UTC  CROP  P10 P10_c01.jpg scan_box=743,1358,1205,1458 size=700x152 on=G03
2026-12-02 15:50:51 UTC  CROP  P15 P15_c01.jpg scan_box=872,1855,982,1922 size=700x426 on=G03
2026-12-02 15:50:51 UTC  CROP  P18 P18_c01.jpg scan_box=720,2280,887,2348 size=700x285
2026-12-02 15:50:51 UTC  CROP  P20 P20_c01.jpg scan_box=23,2015,337,2234 size=700x488
2026-12-02 15:52:22 UTC  CROP  P06 P06_c02.jpg scan_box=1503,753,1574,820 size=700x661
2026-12-02 15:52:22 UTC  CROP  P09 P09_c01.jpg scan_box=1312,1189,1631,1283 size=700x206 on=G02
2026-12-02 15:52:22 UTC  CROP  P01 P01_c01.jpg scan_box=648,240,764,319 size=700x477
2026-12-02 15:53:06 UTC  READINGS  places=12 letters=14 seen_sha256=158e06965e86406e29bb438a40e09cecbaa7a4e8efcdb19a78245ce6d243a1ac
2026-12-02 15:54:45 UTC  CROP  X01 X01_c01.jpg scan_box=432,604,549,671 size=700x401 on=G01
2026-12-02 15:54:46 UTC  CROP  X02 X02_c01.jpg scan_box=1009,1370,1115,1431 size=700x403 on=G03
2026-12-02 15:56:04 UTC  APPLY  places=12 changed=13 page_sha256=0c05486e0ee35b0981d422d97305adb18d317c962d2794454a6c770b61fe0d2a answers_sha256=f16c12bee924aa2196a8c04f02764bee6d6f0b75bd4a70ec3d9dca1f3d7b6299 unknown_commands=0
2026-12-02 15:56:04 UTC  DONE  all conditions hold
```
