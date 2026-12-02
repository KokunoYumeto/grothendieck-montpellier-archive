# How the run worked: Q67_06_67_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_06_67_037

Page: cote 67, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:25 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=22
2026-12-02 11:50:55 UTC  CROP  P01 P01_c01.jpg scan_box=895,284,1125,354 size=700x213
2026-12-02 11:50:55 UTC  CROP  P04 P04_c01.jpg scan_box=1268,497,1807,648 size=700x196 on=page.jpg
2026-12-02 11:50:55 UTC  CROP  P05 P05_c01.jpg scan_box=1153,604,1392,691 size=700x255
2026-12-02 11:50:56 UTC  CROP  P06 P06_c01.jpg scan_box=144,773,261,861 size=700x526
2026-12-02 11:50:56 UTC  CROP  P07 P07_c01.jpg scan_box=606,787,846,896 size=700x318
2026-12-02 11:50:56 UTC  CROP  P09 P09_c01.jpg scan_box=412,898,654,1052 size=700x445
2026-12-02 11:50:56 UTC  CROP  P12 P12_c01.jpg scan_box=836,1168,978,1256 size=700x434
2026-12-02 11:50:56 UTC  CROP  P13 P13_c01.jpg scan_box=1007,1117,1369,1246 size=700x249
2026-12-02 11:50:56 UTC  CROP  P13 P13_c02.jpg scan_box=1360,1107,1814,1216 size=700x168
2026-12-02 11:50:57 UTC  CROP  P14 P14_c01.jpg scan_box=1167,1245,1771,1359 size=700x132
2026-12-02 11:50:57 UTC  CROP  P15 P15_c01.jpg scan_box=335,1460,451,1558 size=700x591
2026-12-02 11:50:57 UTC  CROP  P16 P16_c01.jpg scan_box=448,1538,689,1703 size=700x479
2026-12-02 11:50:57 UTC  CROP  P17 P17_c01.jpg scan_box=708,1576,991,1688 size=700x277
2026-12-02 11:50:57 UTC  CROP  P18 P18_c01.jpg scan_box=217,1735,332,1823 size=700x536
2026-12-02 11:50:58 UTC  CROP  P21 P21_c01.jpg scan_box=194,1861,297,1967 size=680x700
2026-12-02 11:50:58 UTC  CROP  P23 P23_c01.jpg scan_box=1843,1014,2196,1349 size=700x664
2026-12-02 11:50:58 UTC  CROP  P23 P23_c02.jpg scan_box=1843,1291,2196,1626 size=700x664
2026-12-02 11:52:34 UTC  READINGS  places=15 letters=30 seen_sha256=b2e362d3bfe25ffc9584b8bbebe988797abbe9a4bbd571d7b6155f28a308be2f
2026-12-02 11:56:05 UTC  APPLY  places=15 changed=7 page_sha256=e20d65fdcfa2f9e05c056c2ac36b7938fd872fb973365df740099f13a11af0dd answers_sha256=89ec058da7177182fca8677df16e260cc3b5566f941834c9391780bd5575fecc unknown_commands=0
2026-12-02 11:56:06 UTC  DONE  all conditions hold
2026-12-02 12:09:48 UTC  DONE  all conditions hold
2026-12-02 12:14:13 UTC  DONE  all conditions hold
```
