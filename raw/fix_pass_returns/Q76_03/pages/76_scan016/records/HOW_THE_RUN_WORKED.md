# How the run worked: Q76_03_76_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_03_76_016

Page: cote 76, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 10:02:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:31 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=27
2026-12-02 09:36:39 UTC  CROP  P01 P01_c01.jpg scan_box=479,19,582,126 size=674x700
2026-12-02 09:36:39 UTC  CROP  P03 P03_c01.jpg scan_box=693,105,865,183 size=700x317
2026-12-02 09:36:39 UTC  CROP  P05 P05_c01.jpg scan_box=1390,181,1567,268 size=700x344
2026-12-02 09:36:40 UTC  CROP  P07 P07_c01.jpg scan_box=838,339,934,398 size=700x430
2026-12-02 09:36:40 UTC  CROP  P08 P08_c01.jpg scan_box=361,398,619,480 size=700x222
2026-12-02 09:36:40 UTC  CROP  P11 P11_c01.jpg scan_box=1129,458,1463,525 size=700x140
2026-12-02 09:36:40 UTC  CROP  P12 P12_c01.jpg scan_box=861,618,1214,695 size=700x153
2026-12-02 09:36:40 UTC  CROP  P14 P14_c01.jpg scan_box=747,714,1023,832 size=700x299
2026-12-02 09:36:41 UTC  CROP  P15 P15_c01.jpg scan_box=1393,812,1494,887 size=700x520
2026-12-02 09:36:41 UTC  CROP  P16 P16_c01.jpg scan_box=590,916,746,992 size=700x341
2026-12-02 09:36:41 UTC  CROP  P16 P16_c02.jpg scan_box=729,956,959,1040 size=700x256
2026-12-02 09:36:41 UTC  CROP  P17 P17_c01.jpg scan_box=1068,1247,1309,1353 size=700x308
2026-12-02 09:36:41 UTC  CROP  P17 P17_c02.jpg scan_box=1297,1252,1640,1375 size=700x251
2026-12-02 09:36:41 UTC  CROP  P18 P18_c01.jpg scan_box=611,1463,849,1581 size=700x347
2026-12-02 09:36:42 UTC  CROP  P19 P19_c01.jpg scan_box=340,1589,493,1657 size=700x311
2026-12-02 09:36:42 UTC  CROP  P21 P21_c01.jpg scan_box=245,1838,557,1919 size=700x182
2026-12-02 09:36:42 UTC  CROP  P22 P22_c01.jpg scan_box=308,1940,865,2057 size=700x147
2026-12-02 09:36:42 UTC  CROP  P23 P23_c01.jpg scan_box=1099,2095,1324,2185 size=700x280
2026-12-02 09:36:42 UTC  CROP  P24 P24_c01.jpg scan_box=254,2220,338,2266 size=700x383
2026-12-02 09:36:43 UTC  CROP  P25 P25_c01.jpg scan_box=829,2155,1070,2258 size=700x299
2026-12-02 09:36:43 UTC  CROP  P25 P25_c02.jpg scan_box=1241,2167,1603,2243 size=700x147
2026-12-02 09:36:43 UTC  CROP  P26 P26_c01.jpg scan_box=631,2251,1014,2319 size=700x124
2026-12-02 09:36:43 UTC  CROP  P29 P29_c01.jpg scan_box=13,199,189,383 size=670x700 on=G01
2026-12-02 09:36:43 UTC  CROP  P30 P30_c01.jpg scan_box=52,1268,470,1393 size=700x209 on=G03
2026-12-02 09:36:43 UTC  CROP  P30 P30_c02.jpg scan_box=455,1253,943,1388 size=700x194 on=G03
2026-12-02 09:37:56 UTC  CROP  P17 P17_c03.jpg scan_box=1450,1318,1652,1383 size=700x225
2026-12-02 09:37:56 UTC  CROP  P24 P24_c02.jpg scan_box=260,2205,369,2268 size=700x405
2026-12-02 09:37:56 UTC  CROP  P26 P26_c02.jpg scan_box=267,2256,656,2331 size=700x135
2026-12-02 09:39:19 UTC  READINGS  places=22 letters=42 seen_sha256=7d3e695bcf693ebbcdc7738ba15c5e6eddf832ea384875725fe14c693c30b545
2026-12-02 09:40:43 UTC  CROP  P03 P03_c02.jpg scan_box=650,115,878,202 size=700x267
2026-12-02 09:40:43 UTC  CROP  P17 P17_c04.jpg scan_box=623,1179,819,1246 size=700x239
2026-12-02 09:42:49 UTC  APPLY  places=22 changed=9 page_sha256=7c9c5f78fa56a874240d3f1f9a582a5f35cbcdde777c0aa9f5cabe4f14ef13b0 answers_sha256=3560d539946059a1698e29d54b355dd6e4a04bf09ca47b6562b693bd56e1e7fa unknown_commands=0
2026-12-02 09:42:49 UTC  DONE  all conditions hold
2026-12-02 10:02:52 UTC  DONE  all conditions hold
```
