# How the run worked: Q156x5s_03_156-5_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_03_156-5_017

Page: cote 156-5, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

24 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:48 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=27
2026-12-02 15:41:35 UTC  CROP  P01 P01_c01.jpg scan_box=714,85,892,179 size=700x370
2026-12-02 15:41:36 UTC  CROP  P02 P02_c01.jpg scan_box=933,90,1069,192 size=700x525
2026-12-02 15:41:36 UTC  CROP  P05 P05_c01.jpg scan_box=265,508,471,639 size=700x445
2026-12-02 15:41:36 UTC  CROP  P06 P06_c01.jpg scan_box=1271,561,1586,671 size=700x244
2026-12-02 15:41:36 UTC  CROP  P09 P09_c01.jpg scan_box=1489,785,1673,900 size=700x438
2026-12-02 15:41:37 UTC  CROP  P11 P11_c01.jpg scan_box=227,1066,812,1236 size=700x203
2026-12-02 15:41:37 UTC  CROP  P12 P12_c01.jpg scan_box=553,1156,700,1270 size=700x543
2026-12-02 15:41:37 UTC  CROP  P13 P13_c01.jpg scan_box=1248,1059,1474,1191 size=700x409
2026-12-02 15:41:37 UTC  CROP  P14 P14_c01.jpg scan_box=239,1382,531,1528 size=700x350
2026-12-02 15:41:38 UTC  CROP  P15 P15_c01.jpg scan_box=815,1456,1657,1647 size=700x159 on=G04
2026-12-02 15:41:38 UTC  CROP  P16 P16_c01.jpg scan_box=1043,1722,1385,1843 size=700x248
2026-12-02 15:41:38 UTC  CROP  P17 P17_c01.jpg scan_box=332,1877,804,2044 size=700x248
2026-12-02 15:41:38 UTC  CROP  P18 P18_c01.jpg scan_box=536,1915,1035,2035 size=700x168 on=G04
2026-12-02 15:41:39 UTC  CROP  P19 P19_c01.jpg scan_box=1327,1878,1584,1978 size=700x272 on=G04
2026-12-02 15:41:39 UTC  CROP  P20 P20_c01.jpg scan_box=253,2091,490,2186 size=700x281
2026-12-02 15:41:39 UTC  CROP  P21 P21_c01.jpg scan_box=529,2088,618,2166 size=700x613
2026-12-02 15:41:39 UTC  CROP  P22 P22_c01.jpg scan_box=754,2049,933,2135 size=700x336
2026-12-02 15:41:40 UTC  CROP  P23 P23_c01.jpg scan_box=785,2109,990,2228 size=700x406
2026-12-02 15:41:40 UTC  CROP  P24 P24_c01.jpg scan_box=597,2186,1099,2302 size=700x162
2026-12-02 15:41:40 UTC  CROP  P24 P24_c02.jpg scan_box=1088,2164,1555,2270 size=700x159
2026-12-02 15:41:40 UTC  CROP  P25 P25_c01.jpg scan_box=979,2254,1218,2347 size=700x272
2026-12-02 15:41:41 UTC  CROP  P26 P26_c01.jpg scan_box=1250,2219,1433,2311 size=700x352
2026-12-02 15:41:41 UTC  CROP  P27 P27_c01.jpg scan_box=1401,2207,1612,2315 size=700x358
2026-12-02 15:41:41 UTC  CROP  P28 P28_c01.jpg scan_box=975,245,1622,413 size=700x182 on=G01
2026-12-02 15:41:42 UTC  CROP  P29 P29_c01.jpg scan_box=28,1652,284,1942 size=618x700 on=G04
2026-12-02 15:42:33 UTC  CROP  P17 P17_c02.jpg scan_box=1189,1841,1484,1930 size=700x211 on=G04
2026-12-02 15:42:33 UTC  CROP  P24 P24_c03.jpg scan_box=381,2244,814,2358 size=700x184
2026-12-02 15:43:17 UTC  READINGS  places=24 letters=28 seen_sha256=17ad9fb23f43771be568106c775191c028571898615e2e6ad542b9f046336b18
2026-12-02 15:45:31 UTC  CROP-REFUSED  P16 used=27 cap=27
2026-12-02 15:46:38 UTC  APPLY  places=24 changed=17 page_sha256=7a8cb1b2d1976c89393c15ca2c8c11b049588b9071b99ef274fbc02f09177f4f answers_sha256=875ab899c82ed64aa65528ccc906168c1f958c160a56b83290c705ecced3b7e6 unknown_commands=0
2026-12-02 15:46:38 UTC  DONE  all conditions hold
```
