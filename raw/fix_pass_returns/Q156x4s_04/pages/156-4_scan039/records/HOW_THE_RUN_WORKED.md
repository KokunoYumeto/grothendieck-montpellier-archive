# How the run worked: Q156x4s_04_156-4_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_04_156-4_039

Page: cote 156-4, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:32 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=13
2026-12-02 15:52:44 UTC  CROP  P01 P01_c01.jpg scan_box=945,200,1052,286 size=700x563
2026-12-02 15:52:44 UTC  CROP  X01 X01_c01.jpg scan_box=1464,204,1575,286 size=700x517 on=G01
2026-12-02 15:52:45 UTC  CROP  P03 P03_c01.jpg scan_box=648,642,865,742 size=700x323
2026-12-02 15:52:45 UTC  CROP  P06 P06_c01.jpg scan_box=986,725,1639,812 size=700x93
2026-12-02 15:52:46 UTC  CROP  P07 P07_c01.jpg scan_box=243,800,501,901 size=700x274
2026-12-02 15:52:46 UTC  CROP  P09 P09_c01.jpg scan_box=1289,1224,1569,1317 size=700x232
2026-12-02 15:52:46 UTC  CROP  P11 P11_c01.jpg scan_box=464,1846,774,1966 size=700x271
2026-12-02 15:52:47 UTC  CROP  P12 P12_c01.jpg scan_box=765,1898,859,1974 size=700x566
2026-12-02 15:52:47 UTC  CROP  P13 P13_c01.jpg scan_box=1248,1861,1527,1976 size=700x289
2026-12-02 15:52:48 UTC  CROP  P14 P14_c01.jpg scan_box=15,287,674,881 size=700x631 on=page.jpg
2026-12-02 15:52:48 UTC  CROP  P15 P15_c01.jpg scan_box=21,802,428,957 size=700x267 on=G02
2026-12-02 15:52:49 UTC  CROP  P16 P16_c01.jpg scan_box=3,793,331,1471 size=339x700 on=page.jpg
2026-12-02 15:52:49 UTC  CROP  P18 P18_c01.jpg scan_box=7,1096,323,1798 size=315x700 on=page.jpg
2026-12-02 15:52:50 UTC  CROP  P19 P19_c01.jpg scan_box=15,1112,323,1591 size=450x700 on=page.jpg
2026-12-02 15:52:50 UTC  CROP  P21 P21_c01.jpg scan_box=99,398,583,670 size=700x393 on=page.jpg
2026-12-02 15:52:50 UTC  CROP  X02 X02_c01.jpg scan_box=451,1854,549,1895 size=700x293 on=G04
2026-12-02 15:52:51 UTC  CROP  X03 X03_c01.jpg scan_box=1208,1799,1319,1866 size=700x423 on=G04
2026-12-02 15:55:02 UTC  READINGS  places=14 letters=20 seen_sha256=e58c7a50ad14e97cad262b3c88c44476067cd3587b82eb9923f551cf47e3d3af
2026-12-02 15:58:06 UTC  APPLY  places=14 changed=7 page_sha256=ff230b8229d00c6f1ae62c9738b7e0f4d235e74508418b8cfec4b32e7967997d answers_sha256=8638e80e59556e88add496f2d0ec94cf36c7ff440f5be99501584f7f55c49b8e unknown_commands=0
2026-12-02 15:58:06 UTC  DONE  all conditions hold
```
