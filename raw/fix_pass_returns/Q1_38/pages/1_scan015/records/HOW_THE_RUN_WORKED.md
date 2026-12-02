# How the run worked: Q1_38_1_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_38_1_015

Page: cote 1, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:53 UTC  PLACES  places=23 pictures=4 his=2 placed_by_map=36
2026-12-02 09:16:59 UTC  CROP  P01 P01_c01.jpg scan_box=1276,62,1447,138 size=700x311
2026-12-02 09:16:59 UTC  CROP  P02 P02_c01.jpg scan_box=1455,49,1632,139 size=700x356
2026-12-02 09:17:00 UTC  CROP  P03 P03_c01.jpg scan_box=479,182,789,279 size=700x219
2026-12-02 09:17:00 UTC  CROP  P06 P06_c01.jpg scan_box=1421,218,1623,300 size=700x284
2026-12-02 09:17:00 UTC  CROP  P08 P08_c01.jpg scan_box=1303,356,1432,443 size=700x472
2026-12-02 09:17:00 UTC  CROP  P10 P10_c01.jpg scan_box=893,436,1145,531 size=700x264
2026-12-02 09:17:00 UTC  CROP  P12 P12_c01.jpg scan_box=395,551,586,613 size=700x227
2026-12-02 09:17:00 UTC  CROP  P16 P16_c01.jpg scan_box=294,618,435,716 size=700x487
2026-12-02 09:17:01 UTC  CROP  P18 P18_c01.jpg scan_box=1527,639,1682,747 size=700x488
2026-12-02 09:17:01 UTC  CROP  P19 P19_c01.jpg scan_box=1254,743,1366,842 size=700x619
2026-12-02 09:17:01 UTC  CROP  P22 P22_c01.jpg scan_box=729,910,841,981 size=700x444
2026-12-02 09:17:01 UTC  CROP  P25 P25_c01.jpg scan_box=611,994,1162,1076 size=700x104
2026-12-02 09:17:01 UTC  CROP  P27 P27_c01.jpg scan_box=362,1086,626,1158 size=700x191
2026-12-02 09:17:01 UTC  CROP  P28 P28_c01.jpg scan_box=670,1172,913,1274 size=700x294
2026-12-02 09:17:01 UTC  CROP  P30 P30_c01.jpg scan_box=372,1276,485,1351 size=700x465
2026-12-02 09:17:02 UTC  CROP  P31 P31_c01.jpg scan_box=740,1295,1210,1391 size=700x143
2026-12-02 09:17:02 UTC  CROP  P33 P33_c01.jpg scan_box=1051,1414,1475,1485 size=700x117
2026-12-02 09:17:02 UTC  CROP  P34 P34_c01.jpg scan_box=580,1524,1003,1649 size=700x207
2026-12-02 09:17:02 UTC  CROP  P35 P35_c01.jpg scan_box=1239,1559,1489,1657 size=700x274
2026-12-02 09:17:02 UTC  CROP  P36 P36_c01.jpg scan_box=937,1659,1346,1827 size=700x288
2026-12-02 09:17:02 UTC  CROP  P38 P38_c01.jpg scan_box=0,277,329,647 size=622x700 on=page.jpg
2026-12-02 09:17:03 UTC  CROP  P39 P39_c01.jpg scan_box=7,756,344,1316 size=421x700 on=page.jpg
2026-12-02 09:18:28 UTC  CROP  P03 P03_c02.jpg scan_box=256,186,492,261 size=700x222
2026-12-02 09:18:28 UTC  CROP  P22 P22_c02.jpg scan_box=620,898,721,985 size=700x603
2026-12-02 09:18:28 UTC  CROP  P05 P05_c01.jpg scan_box=1028,204,1301,274 size=700x179
2026-12-02 09:18:28 UTC  CROP  P04 P04_c01.jpg scan_box=515,182,756,270 size=700x256 on=G01
2026-12-02 09:18:28 UTC  CROP  P36 P36_c02.jpg scan_box=619,1670,861,1762 size=700x266
2026-12-02 09:19:02 UTC  READINGS  places=23 letters=45 seen_sha256=04aeba8d4592b3158626af68b8d477f1bbfc32a2e1b85f1fd52a6d7953491946
2026-12-02 09:21:11 UTC  CROP  X01 X01_c01.jpg scan_box=36,537,132,629 size=700x671 on=page.jpg
2026-12-02 09:21:12 UTC  CROP  X02 X02_c01.jpg scan_box=1404,355,1558,440 size=700x386 on=G01
2026-12-02 09:22:50 UTC  APPLY  places=23 changed=6 page_sha256=09256b4f739eb2eac2c188167ed4754775ffe72bd775643f0b455cd656ab3354 answers_sha256=32263e98c7508b6b69b16798db2048cd5f259ebd97395c3951c40076eff473f4 unknown_commands=0
2026-12-02 09:22:50 UTC  DONE  all conditions hold
2026-12-02 09:35:29 UTC  DONE  all conditions hold
```
