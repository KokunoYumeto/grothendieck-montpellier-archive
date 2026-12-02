# How the run worked: Q87_03_87_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_03_87_019

Page: cote 87, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 10:01:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:48:46 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=25
2026-12-02 09:50:18 UTC  CROP  P01 P01_c01.jpg scan_box=894,52,976,119 size=700x572
2026-12-02 09:50:18 UTC  CROP  P02 P02_c01.jpg scan_box=1129,49,1202,132 size=616x700
2026-12-02 09:50:18 UTC  CROP  P03 P03_c01.jpg scan_box=1394,139,1583,219 size=700x296
2026-12-02 09:50:18 UTC  CROP  P04 P04_c01.jpg scan_box=1312,243,1398,306 size=700x513
2026-12-02 09:50:18 UTC  CROP  P06 P06_c01.jpg scan_box=1467,602,1588,693 size=700x526
2026-12-02 09:50:18 UTC  CROP  P06 P06_c02.jpg scan_box=235,689,603,766 size=700x146
2026-12-02 09:50:18 UTC  CROP  P07 P07_c01.jpg scan_box=512,727,645,831 size=700x547
2026-12-02 09:50:19 UTC  CROP  P09 P09_c01.jpg scan_box=1437,688,1645,773 size=700x286
2026-12-02 09:50:19 UTC  CROP  P11 P11_c01.jpg scan_box=697,785,819,871 size=700x493
2026-12-02 09:50:19 UTC  CROP  P12 P12_c01.jpg scan_box=704,806,1337,889 size=700x92
2026-12-02 09:50:19 UTC  CROP  P13 P13_c01.jpg scan_box=437,1205,540,1284 size=700x537
2026-12-02 09:50:19 UTC  CROP  P15 P15_c01.jpg scan_box=528,1251,1204,1366 size=700x119
2026-12-02 09:50:19 UTC  CROP  P16 P16_c01.jpg scan_box=985,1466,1324,1562 size=700x198
2026-12-02 09:50:20 UTC  CROP  P17 P17_c01.jpg scan_box=1440,1458,1659,1559 size=700x323
2026-12-02 09:50:20 UTC  CROP  P18 P18_c01.jpg scan_box=875,1775,1121,1880 size=700x299
2026-12-02 09:50:20 UTC  CROP  P19 P19_c01.jpg scan_box=1305,1764,1436,1864 size=700x534
2026-12-02 09:50:20 UTC  CROP  P22 P22_c01.jpg scan_box=603,1979,1014,2109 size=700x221
2026-12-02 09:50:20 UTC  CROP  P23 P23_c01.jpg scan_box=1301,2010,1471,2123 size=700x465
2026-12-02 09:50:20 UTC  CROP  P25 P25_c01.jpg scan_box=1209,2201,1407,2271 size=700x247
2026-12-02 09:50:20 UTC  CROP  X01 X01_c01.jpg scan_box=1457,2003,1569,2099 size=700x600 on=G04
2026-12-02 09:52:22 UTC  READINGS  places=18 letters=35 seen_sha256=65bbec0f3daecb9ffbbf5cb9a40d4fc3d3b36c03bee5ac2853e70661d7b76070
2026-12-02 09:58:33 UTC  APPLY  places=18 changed=8 page_sha256=2ae9fa9bd82875134b89ff3a6431f635f1c4eb5a63efcd9884b42359f49b844c answers_sha256=03e67c7e5d521c7da48b3c063ef1b977754a30592dbe809179f6bc09597c9263 unknown_commands=0
2026-12-02 09:58:33 UTC  DONE  all conditions hold
2026-12-02 10:01:39 UTC  DONE  all conditions hold
```
