# How the run worked: Q34_04_34_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_04_34_008

Page: cote 34, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:48 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=25
2026-12-02 11:54:13 UTC  CROP  P01 P01_c01.jpg scan_box=931,46,1044,131 size=700x527
2026-12-02 11:54:14 UTC  CROP  P04 P04_c01.jpg scan_box=534,484,882,564 size=700x161
2026-12-02 11:54:14 UTC  CROP  P04 P04_c02.jpg scan_box=875,481,1191,555 size=700x164
2026-12-02 11:54:14 UTC  CROP  P06 P06_c01.jpg scan_box=1460,707,1533,765 size=700x556
2026-12-02 11:54:14 UTC  CROP  P06 P06_c02.jpg scan_box=268,833,536,898 size=700x170
2026-12-02 11:54:14 UTC  CROP  P07 P07_c01.jpg scan_box=1077,809,1181,875 size=700x444
2026-12-02 11:54:14 UTC  CROP  P10 P10_c01.jpg scan_box=668,828,812,947 size=700x578
2026-12-02 11:54:15 UTC  CROP  P13 P13_c01.jpg scan_box=1222,1050,1377,1122 size=700x325
2026-12-02 11:54:15 UTC  CROP  P14 P14_c01.jpg scan_box=1188,1138,1657,1236 size=700x146
2026-12-02 11:54:15 UTC  CROP  P18 P18_c01.jpg scan_box=1096,1405,1305,1498 size=700x311
2026-12-02 11:54:15 UTC  CROP  P19 P19_c01.jpg scan_box=1335,1494,1618,1576 size=700x203
2026-12-02 11:54:15 UTC  CROP  P21 P21_c01.jpg scan_box=386,1615,667,1688 size=700x182
2026-12-02 11:54:16 UTC  CROP  P22 P22_c01.jpg scan_box=814,1684,1215,1754 size=700x122
2026-12-02 11:54:16 UTC  CROP  P23 P23_c01.jpg scan_box=1021,1847,1267,1930 size=700x236
2026-12-02 11:54:16 UTC  CROP  P24 P24_c01.jpg scan_box=874,1931,1090,2002 size=700x230
2026-12-02 11:54:16 UTC  CROP  P25 P25_c01.jpg scan_box=716,2008,890,2072 size=700x257
2026-12-02 11:54:16 UTC  CROP  P26 P26_c01.jpg scan_box=65,34,245,133 size=700x385 on=G01
2026-12-02 11:55:02 UTC  CROP  P04 P04_c03.jpg scan_box=806,493,898,554 size=700x464
2026-12-02 11:55:29 UTC  READINGS  places=16 letters=31 seen_sha256=f105dc59ea4b4253852eae94cc08fa0c7ab8ec7a3a81c22a54154269ac6b92bb
2026-12-02 11:56:46 UTC  CROP  X01 X01_c01.jpg scan_box=402,1877,484,1933 size=700x478 on=G06
2026-12-02 11:57:36 UTC  APPLY  places=16 changed=8 page_sha256=c540192676b9a5828ff99f8891d0381aa3eb0d298612a686331e39641cbfbe5d answers_sha256=1a3f2912d794120f652afb5f5fe9b51ea84165336ed425ab24dcd953950841df unknown_commands=0
2026-12-02 11:57:36 UTC  DONE  all conditions hold
2026-12-02 12:06:54 UTC  DONE  all conditions hold
```
