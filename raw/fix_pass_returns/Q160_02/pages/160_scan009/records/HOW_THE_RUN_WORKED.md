# How the run worked: Q160_02_160_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_02_160_009

Page: cote 160, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:27 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=24
2026-12-02 09:09:02 UTC  CROP  P02 P02_c01.jpg scan_box=1113,46,1494,141 size=700x175
2026-12-02 09:09:02 UTC  CROP  P03 P03_c01.jpg scan_box=247,157,638,246 size=700x159
2026-12-02 09:09:02 UTC  CROP  P07 P07_c01.jpg scan_box=746,272,930,399 size=700x483
2026-12-02 09:09:03 UTC  CROP  P08 P08_c01.jpg scan_box=373,429,726,533 size=700x206
2026-12-02 09:09:03 UTC  CROP  P09 P09_c01.jpg scan_box=725,446,988,528 size=700x218
2026-12-02 09:09:03 UTC  CROP  P10 P10_c01.jpg scan_box=630,543,922,637 size=700x225
2026-12-02 09:09:03 UTC  CROP  P11 P11_c01.jpg scan_box=562,636,872,774 size=700x312
2026-12-02 09:09:03 UTC  CROP  P11 P11_c02.jpg scan_box=944,659,1306,774 size=700x222
2026-12-02 09:09:04 UTC  CROP  P13 P13_c01.jpg scan_box=870,829,1224,897 size=700x134
2026-12-02 09:09:04 UTC  CROP  P14 P14_c01.jpg scan_box=1210,921,1595,1046 size=700x227
2026-12-02 09:09:04 UTC  CROP  P18 P18_c01.jpg scan_box=408,1351,565,1471 size=700x535
2026-12-02 09:09:04 UTC  CROP  P22 P22_c01.jpg scan_box=418,1659,539,1730 size=700x411
2026-12-02 09:09:04 UTC  CROP  P22 P22_c02.jpg scan_box=577,1651,834,1830 size=700x488
2026-12-02 09:09:05 UTC  CROP  P23 P23_c01.jpg scan_box=717,1850,1016,2077 size=700x531
2026-12-02 09:09:05 UTC  CROP  P23 P23_c02.jpg scan_box=307,1861,582,2005 size=700x367
2026-12-02 09:09:05 UTC  CROP  P24 P24_c01.jpg scan_box=295,2213,443,2290 size=700x364
2026-12-02 09:09:05 UTC  CROP  P24 P24_c02.jpg scan_box=759,2161,1130,2353 size=700x362
2026-12-02 09:09:05 UTC  CROP  P25 P25_c01.jpg scan_box=1222,1810,1604,2032 size=700x407 on=G05
2026-12-02 09:10:40 UTC  READINGS  places=14 letters=27 seen_sha256=f923b7de079205adbf91f9271be511db7446521c5bb23ad5fd0ca74fb4eac41e
2026-12-02 09:11:53 UTC  CROP  P13 P13_c02.jpg scan_box=44,874,140,983 size=617x700 on=page.jpg
2026-12-02 09:13:21 UTC  APPLY  places=14 changed=6 page_sha256=302470c4be6e51848947bdf382fa8932144d4f1903abfd7058ced474fc47dcf5 answers_sha256=3e04895a9c3cce02b17efbcc43cdf0f2e655545a84194ae686aca6dfff07de28 unknown_commands=0
2026-12-02 09:13:21 UTC  DONE  all conditions hold
2026-12-02 09:33:37 UTC  DONE  all conditions hold
```
