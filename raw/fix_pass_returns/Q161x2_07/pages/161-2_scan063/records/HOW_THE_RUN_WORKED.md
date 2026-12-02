# How the run worked: Q161x2_07_161-2_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_07_161-2_063

Page: cote 161-2, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 6 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:59 UTC  PLACES  places=31 pictures=9 his=0 placed_by_map=35
2026-12-02 12:00:37 UTC  CROP  P02 P02_c01.jpg scan_box=622,188,737,261 size=700x444
2026-12-02 12:00:37 UTC  CROP  P05 P05_c01.jpg scan_box=427,433,613,495 size=700x233
2026-12-02 12:00:37 UTC  CROP  P06 P06_c01.jpg scan_box=739,466,1104,515 size=700x94
2026-12-02 12:00:38 UTC  CROP  P07 P07_c01.jpg scan_box=1270,460,1495,516 size=700x174
2026-12-02 12:00:38 UTC  CROP  P08 P08_c01.jpg scan_box=309,713,572,815 size=700x271
2026-12-02 12:00:38 UTC  CROP  P08 P08_c02.jpg scan_box=850,615,1086,673 size=700x172
2026-12-02 12:00:38 UTC  CROP  P09 P09_c01.jpg scan_box=315,852,956,932 size=700x87
2026-12-02 12:00:39 UTC  CROP  P10 P10_c01.jpg scan_box=671,943,808,990 size=700x240
2026-12-02 12:00:39 UTC  CROP  P12 P12_c01.jpg scan_box=562,989,673,1071 size=700x517
2026-12-02 12:00:39 UTC  CROP  P13 P13_c01.jpg scan_box=1046,998,1169,1058 size=700x341
2026-12-02 12:00:39 UTC  CROP  P14 P14_c01.jpg scan_box=597,1070,747,1125 size=700x257
2026-12-02 12:00:39 UTC  CROP  P15 P15_c01.jpg scan_box=1330,1123,1586,1195 size=700x197
2026-12-02 12:00:40 UTC  CROP  P16 P16_c01.jpg scan_box=192,1228,255,1292 size=689x700
2026-12-02 12:00:40 UTC  CROP  P17 P17_c01.jpg scan_box=734,1217,819,1292 size=700x618
2026-12-02 12:00:40 UTC  CROP  P18 P18_c01.jpg scan_box=205,1342,454,1435 size=700x261
2026-12-02 12:00:40 UTC  CROP  P22 P22_c01.jpg scan_box=539,1610,602,1674 size=689x700
2026-12-02 12:00:40 UTC  CROP  P24 P24_c01.jpg scan_box=814,1656,1147,1734 size=700x164
2026-12-02 12:00:41 UTC  CROP  P26 P26_c01.jpg scan_box=955,1761,1089,1806 size=700x235
2026-12-02 12:00:41 UTC  CROP  P27 P27_c01.jpg scan_box=707,1877,1081,1961 size=700x157
2026-12-02 12:00:41 UTC  CROP  P28 P28_c01.jpg scan_box=1575,1888,1662,1936 size=700x386
2026-12-02 12:00:41 UTC  CROP  P29 P29_c01.jpg scan_box=335,1965,399,2045 size=560x700
2026-12-02 12:00:42 UTC  CROP  P31 P31_c01.jpg scan_box=1333,1963,1544,2019 size=700x186
2026-12-02 12:00:42 UTC  CROP  P33 P33_c01.jpg scan_box=809,2033,892,2101 size=700x573
2026-12-02 12:00:42 UTC  CROP  P34 P34_c01.jpg scan_box=708,2097,867,2159 size=700x273
2026-12-02 12:00:42 UTC  CROP  P36 P36_c01.jpg scan_box=11,447,393,879 size=619x700
2026-12-02 12:00:42 UTC  CROP  P37 P37_c01.jpg scan_box=7,482,436,970 size=615x700 on=page.jpg
2026-12-02 12:00:43 UTC  CROP  P38 P38_c01.jpg scan_box=0,922,228,1288 size=436x700 on=page.jpg
2026-12-02 12:03:02 UTC  READINGS  places=31 letters=60 seen_sha256=9b4feba2e635191c3741c2fffddf5190f5d0d05c3ec04690572eba168de02f57
2026-12-02 12:04:48 UTC  CROP  P01 P01_c01.jpg scan_box=219,29,488,120 size=700x237
2026-12-02 12:04:48 UTC  CROP  P11 P11_c01.jpg scan_box=361,1015,449,1052 size=700x294
2026-12-02 12:04:49 UTC  CROP  P23 P23_c01.jpg scan_box=1406,1618,1625,1681 size=700x201
2026-12-02 12:04:49 UTC  CROP  P37 P37_c02.jpg scan_box=7,690,404,954 size=700x465 on=page.jpg
2026-12-02 12:04:49 UTC  CROP  P38 P38_c02.jpg scan_box=0,922,232,1146 size=700x676 on=page.jpg
2026-12-02 12:04:50 UTC  CROP  X01 X01_c01.jpg scan_box=923,1421,1096,1474 size=700x214 on=G06
2026-12-02 12:04:50 UTC  CROP  X02 X02_c01.jpg scan_box=880,1004,952,1046 size=700x408 on=G05
2026-12-02 12:07:56 UTC  APPLY-STOPPED  row P15: the braces of the reading ', \deleted{\unsure{$(d$|(cas d)} \inserted{(cas $d\unsure{_i}$)}' do not balance; mend the reading.
2026-12-02 12:08:20 UTC  APPLY  places=31 changed=14 page_sha256=2b711b06d25cef522bbacd096f557617cd0855c9f28f7fe1b8cbd299956ab2ad answers_sha256=b37bd3f0456d871111287d10701449ec3c16bf06bde50999a3a25cf83f3460ea unknown_commands=0
2026-12-02 12:08:21 UTC  DONE  all conditions hold
2026-12-02 12:31:08 UTC  APPLY  places=31 changed=14 page_sha256=2b711b06d25cef522bbacd096f557617cd0855c9f28f7fe1b8cbd299956ab2ad answers_sha256=942f0c2adfb8e04d167dd12d0694c155b3ae4a18a7aafba38a037d60955504b3 unknown_commands=0
2026-12-02 12:31:08 UTC  DONE  all conditions hold
2026-12-02 12:32:08 UTC  DONE  all conditions hold
```
