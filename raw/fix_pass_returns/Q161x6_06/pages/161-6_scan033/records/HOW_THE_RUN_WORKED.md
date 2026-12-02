# How the run worked: Q161x6_06_161-6_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_06_161-6_033

Page: cote 161-6, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:43 UTC  PLACES  places=16 pictures=2 his=0 placed_by_map=16
2026-12-02 12:32:38 UTC  CROP  P01 P01_c01.jpg scan_box=363,181,1075,355 size=700x171
2026-12-02 12:32:38 UTC  CROP  P03 P03_c01.jpg scan_box=581,460,918,532 size=700x150
2026-12-02 12:32:38 UTC  CROP  P04 P04_c01.jpg scan_box=361,532,974,690 size=700x180
2026-12-02 12:32:38 UTC  CROP  P05 P05_c01.jpg scan_box=1150,464,1672,627 size=700x219
2026-12-02 12:32:39 UTC  CROP  P06 P06_c01.jpg scan_box=1093,669,1611,746 size=700x104 on=G01
2026-12-02 12:32:39 UTC  CROP  P07 P07_c01.jpg scan_box=304,817,558,888 size=700x196
2026-12-02 12:32:39 UTC  CROP  P08 P08_c01.jpg scan_box=922,792,1185,879 size=700x232
2026-12-02 12:32:39 UTC  CROP  P09 P09_c01.jpg scan_box=535,885,707,950 size=700x265
2026-12-02 12:32:39 UTC  CROP  P10 P10_c01.jpg scan_box=1082,883,1270,953 size=700x261
2026-12-02 12:32:40 UTC  CROP  P11 P11_c01.jpg scan_box=409,952,683,1011 size=700x151
2026-12-02 12:32:40 UTC  CROP  P13 P13_c01.jpg scan_box=1194,997,1576,1068 size=700x130
2026-12-02 12:32:40 UTC  CROP  P15 P15_c01.jpg scan_box=691,1097,947,1175 size=700x213
2026-12-02 12:32:40 UTC  CROP  P16 P16_c01.jpg scan_box=549,2240,1158,2405 size=700x190
2026-12-02 12:32:40 UTC  CROP  P16 P16_c02.jpg scan_box=1145,2256,1534,2414 size=700x284
2026-12-02 12:32:41 UTC  CROP  P17 P17_c01.jpg scan_box=28,1083,213,1246 size=700x617 on=G02
2026-12-02 12:32:41 UTC  CROP  P18 P18_c01.jpg scan_box=1120,1075,1670,1331 size=700x326 on=G02
2026-12-02 12:35:26 UTC  CROP  P02 P02_c01.jpg scan_box=164,402,458,552 size=700x357
2026-12-02 12:35:26 UTC  CROP  P03 P03_c02.jpg scan_box=735,448,918,507 size=700x226
2026-12-02 12:35:26 UTC  CROP  P16 P16_c03.jpg scan_box=818,1704,1352,1903 size=700x261
2026-12-02 12:35:26 UTC  CROP  P16 P16_c04.jpg scan_box=698,2465,1041,2570 size=700x214
2026-12-02 12:38:03 UTC  READINGS  places=16 letters=31 seen_sha256=dabe9fd8a3fd86ff4cad1a44d6444ca1a1c96028624e8694a9ccd2ca295f1d14
2026-12-02 12:42:06 UTC  CROP  P16 P16_c05.jpg scan_box=691,1866,1363,2045 size=700x186
2026-12-02 12:47:44 UTC  APPLY  places=16 changed=8 page_sha256=925675b22fd59eedb1336803ef7758225ec12a1dc612eba691a0a678a7c001be answers_sha256=17cca629a78eecaeae87d978e0bd05c0a4923dea268ba8b16cc126beaf622207 unknown_commands=0
2026-12-02 12:47:44 UTC  DONE  all conditions hold
2026-12-02 13:02:27 UTC  DONE  all conditions hold
```
