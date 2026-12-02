# How the run worked: Q14_09_14_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_09_14_024

Page: cote 14, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:33 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=20
2026-12-02 11:33:18 UTC  CROP  P01 P01_c01.jpg scan_box=529,173,840,275 size=700x230 on=G01
2026-12-02 11:33:18 UTC  CROP  P02 P02_c01.jpg scan_box=486,268,608,327 size=700x339 on=G01
2026-12-02 11:33:19 UTC  CROP  P03 P03_c01.jpg scan_box=1255,255,1627,396 size=700x265 on=G01
2026-12-02 11:33:19 UTC  CROP  P04 P04_c01.jpg scan_box=1011,364,1121,480 size=664x700 on=G01
2026-12-02 11:33:19 UTC  CROP  P05 P05_c01.jpg scan_box=720,478,875,591 size=700x510 on=G01
2026-12-02 11:33:19 UTC  CROP  P06 P06_c01.jpg scan_box=421,672,702,752 size=700x199 on=G02
2026-12-02 11:33:19 UTC  CROP  P07 P07_c01.jpg scan_box=717,671,825,755 size=700x544 on=G02
2026-12-02 11:33:19 UTC  CROP  P08 P08_c01.jpg scan_box=1082,660,1172,748 size=700x684 on=G02
2026-12-02 11:33:20 UTC  CROP  P09 P09_c01.jpg scan_box=546,786,790,847 size=700x175 on=G02
2026-12-02 11:33:20 UTC  CROP  P10 P10_c01.jpg scan_box=1030,763,1137,857 size=700x615 on=G02
2026-12-02 11:33:20 UTC  CROP  P11 P11_c01.jpg scan_box=317,945,846,1088 size=700x189 on=G03
2026-12-02 11:33:20 UTC  CROP  P11 P11_c02.jpg scan_box=1036,989,1271,1055 size=700x197 on=G03
2026-12-02 11:33:20 UTC  CROP  P12 P12_c01.jpg scan_box=488,1107,583,1188 size=700x597 on=G03
2026-12-02 11:33:20 UTC  CROP  P13 P13_c01.jpg scan_box=537,1224,664,1310 size=700x474 on=G03
2026-12-02 11:33:20 UTC  CROP  P14 P14_c01.jpg scan_box=1270,1277,1589,1394 size=700x257 on=G03
2026-12-02 11:33:21 UTC  CROP  P15 P15_c01.jpg scan_box=1477,1350,1654,1429 size=700x312 on=G03
2026-12-02 11:33:21 UTC  CROP  P18 P18_c01.jpg scan_box=613,1773,752,1865 size=700x463 on=G04
2026-12-02 11:33:21 UTC  CROP  P20 P20_c01.jpg scan_box=1158,1967,1515,2050 size=700x163 on=G05
2026-12-02 11:33:21 UTC  CROP  P20 P20_c02.jpg scan_box=308,2049,868,2120 size=700x89 on=G05
2026-12-02 11:33:21 UTC  CROP  P21 P21_c01.jpg scan_box=1004,11,1699,130 size=700x120 on=page.jpg
2026-12-02 11:33:21 UTC  CROP  P23 P23_c01.jpg scan_box=19,2010,169,2133 size=700x574 on=page.jpg
2026-12-02 11:34:55 UTC  READINGS  places=19 letters=33 seen_sha256=609035229412b0129e84ba3b44ab047e3a47cbe294d3bc80c845b09f59987f18
2026-12-02 11:37:09 UTC  CROP  X01 X01_c01.jpg scan_box=1236,465,1439,577 size=700x386 on=G01
2026-12-02 11:37:09 UTC  CROP  X02 X02_c01.jpg scan_box=867,887,971,956 size=700x464 on=G02
2026-12-02 11:37:09 UTC  CROP  X03 X03_c01.jpg scan_box=1190,1232,1380,1330 size=700x361 on=G03
2026-12-02 11:38:45 UTC  APPLY  places=19 changed=13 page_sha256=6ebaa621b901b0d786e2bbe1093186c8abb68828b404cd382b0bc0b6060c3711 answers_sha256=6661fd81f555d415eab2c82b05694d8728504550cdec5b6f21a234d912031378 unknown_commands=0
2026-12-02 11:38:45 UTC  DONE  all conditions hold
2026-12-02 12:10:35 UTC  DONE  all conditions hold
```
