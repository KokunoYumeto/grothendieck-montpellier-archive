# How the run worked: Q137_07_137_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_07_137_031

Page: cote 137, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:12 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=17
2026-12-03 15:43:52 UTC  CROP  P01 P01_c01.jpg scan_box=562,42,767,103 size=700x208
2026-12-03 15:43:52 UTC  CROP  P02 P02_c01.jpg scan_box=954,7,1438,133 size=700x182 on=page.jpg
2026-12-03 15:43:52 UTC  CROP  P03 P03_c01.jpg scan_box=266,120,738,190 size=700x104
2026-12-03 15:43:52 UTC  CROP  P04 P04_c01.jpg scan_box=505,351,1003,473 size=700x171
2026-12-03 15:43:53 UTC  CROP  P06 P06_c01.jpg scan_box=514,471,736,537 size=700x208
2026-12-03 15:43:53 UTC  CROP  P07 P07_c01.jpg scan_box=1015,462,1413,534 size=700x127
2026-12-03 15:43:53 UTC  CROP  P08 P08_c01.jpg scan_box=447,535,559,606 size=700x444
2026-12-03 15:43:53 UTC  CROP  P09 P09_c01.jpg scan_box=525,812,780,894 size=700x225
2026-12-03 15:43:54 UTC  CROP  P09 P09_c02.jpg scan_box=898,794,1025,916 size=700x672
2026-12-03 15:43:55 UTC  CROP  P09 P09_c03.jpg scan_box=1177,789,1351,887 size=700x394
2026-12-03 15:43:55 UTC  CROP  P10 P10_c01.jpg scan_box=699,1216,790,1302 size=700x662
2026-12-03 15:43:55 UTC  CROP  P11 P11_c01.jpg scan_box=303,1315,471,1409 size=700x392
2026-12-03 15:43:56 UTC  CROP  P12 P12_c01.jpg scan_box=585,1312,1136,1403 size=700x116
2026-12-03 15:43:56 UTC  CROP  P15 P15_c01.jpg scan_box=760,1801,1109,1877 size=700x152
2026-12-03 15:43:56 UTC  CROP  P16 P16_c01.jpg scan_box=958,2004,1068,2075 size=700x452
2026-12-03 15:46:33 UTC  CROP  P15 P15_c02.jpg scan_box=909,1806,1015,1865 size=700x390
2026-12-03 15:47:06 UTC  READINGS  places=13 letters=26 seen_sha256=4a5772439b465008e0c7b07255229516548259722b60ddab3cc559c9316fb6f5
2026-12-03 15:48:54 UTC  CROP  X01 X01_c01.jpg scan_box=250,1395,512,1491 size=700x256 on=page.jpg
2026-12-03 15:50:46 UTC  CROP  P13 P13_c01.jpg scan_box=470,1574,600,1664 size=700x485
2026-12-03 15:53:08 UTC  CROP  X02 X02_c01.jpg scan_box=1118,534,1369,610 size=700x212 on=G02
2026-12-03 15:56:31 UTC  APPLY  places=13 changed=6 page_sha256=366897b450b6831de83e643ffd251982589ad71c3c9bbe60a74767912c8a1c9e answers_sha256=40dbdbab54cc2ccc64af79295183ce157a153ab35b2b37f3ab59f1d928d988eb unknown_commands=0
2026-12-03 15:56:31 UTC  DONE  all conditions hold
2026-12-03 15:57:32 UTC  DONE  all conditions hold
```
