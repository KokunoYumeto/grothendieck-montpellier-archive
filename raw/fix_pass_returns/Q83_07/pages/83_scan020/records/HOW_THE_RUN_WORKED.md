# How the run worked: Q83_07_83_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_07_83_020

Page: cote 83, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:46 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=18
2026-12-02 11:44:21 UTC  CROP  P01 P01_c01.jpg scan_box=517,318,681,385 size=700x286
2026-12-02 11:44:21 UTC  CROP  P01 P01_c02.jpg scan_box=524,251,692,314 size=700x262
2026-12-02 11:44:22 UTC  CROP  P02 P02_c01.jpg scan_box=775,661,966,724 size=700x231
2026-12-02 11:44:22 UTC  CROP  P02 P02_c02.jpg scan_box=535,605,636,661 size=700x388
2026-12-02 11:44:22 UTC  CROP  P03 P03_c01.jpg scan_box=439,747,657,828 size=700x260
2026-12-02 11:44:22 UTC  CROP  P03 P03_c02.jpg scan_box=314,718,394,796 size=700x682
2026-12-02 11:44:22 UTC  CROP  P05 P05_c01.jpg scan_box=1053,1105,1280,1176 size=700x219
2026-12-02 11:44:22 UTC  CROP  P06 P06_c01.jpg scan_box=1346,1102,1588,1203 size=700x292 on=G04
2026-12-02 11:44:23 UTC  CROP  P07 P07_c01.jpg scan_box=873,1434,951,1531 size=563x700
2026-12-02 11:44:23 UTC  CROP  P08 P08_c01.jpg scan_box=951,1431,1262,1518 size=700x196
2026-12-02 11:44:23 UTC  CROP  P10 P10_c01.jpg scan_box=1045,1545,1140,1628 size=700x612
2026-12-02 11:44:23 UTC  CROP  P11 P11_c01.jpg scan_box=1136,1543,1222,1601 size=700x472
2026-12-02 11:44:23 UTC  CROP  P12 P12_c01.jpg scan_box=243,1641,514,1709 size=700x176
2026-12-02 11:44:23 UTC  CROP  P13 P13_c01.jpg scan_box=858,1685,1068,1769 size=700x280
2026-12-02 11:44:24 UTC  CROP  P14 P14_c01.jpg scan_box=722,1760,868,1852 size=700x441
2026-12-02 11:44:24 UTC  CROP  P14 P14_c02.jpg scan_box=1134,1934,1313,2050 size=700x454
2026-12-02 11:44:24 UTC  CROP  P16 P16_c01.jpg scan_box=868,2076,1044,2145 size=700x274
2026-12-02 11:44:24 UTC  CROP  P17 P17_c01.jpg scan_box=311,2171,372,2238 size=637x700
2026-12-02 11:44:24 UTC  CROP  P18 P18_c01.jpg scan_box=621,2160,734,2219 size=700x365
2026-12-02 11:44:24 UTC  CROP  P23 P23_c01.jpg scan_box=20,2283,124,2368 size=700x572
2026-12-02 11:47:50 UTC  READINGS  places=17 letters=32 seen_sha256=1de4fdef5219933066722bbcb6adb5771d1ea51b33c3128c123569664e5e792d
2026-12-02 11:51:56 UTC  CROP  P23 P23_c02.jpg scan_box=60,1079,225,1240 size=700x683 on=page.jpg
2026-12-02 11:56:11 UTC  APPLY  places=17 changed=9 page_sha256=1c159a42943ad9fe01224c12106e622b436dc09269b0791a6e97eb2ef7497f08 answers_sha256=b33e30ca65cf57105935768b1529b83bf612f236f03718432ebf3d204792e6db unknown_commands=0
2026-12-02 11:56:11 UTC  DONE  all conditions hold
2026-12-02 12:14:21 UTC  DONE  all conditions hold
```
