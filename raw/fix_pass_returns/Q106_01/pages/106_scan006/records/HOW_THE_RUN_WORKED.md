# How the run worked: Q106_01_106_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_01_106_006

Page: cote 106, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:58 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=30
2026-12-02 08:40:36 UTC  CROP  P01 P01_c01.jpg scan_box=56,95,162,184 size=700x588
2026-12-02 08:40:36 UTC  CROP  P02 P02_c01.jpg scan_box=633,104,842,176 size=700x241
2026-12-02 08:40:36 UTC  CROP  P05 P05_c01.jpg scan_box=295,443,404,522 size=700x507
2026-12-02 08:40:36 UTC  CROP  P06 P06_c01.jpg scan_box=633,435,785,522 size=700x401
2026-12-02 08:40:37 UTC  CROP  P07 P07_c01.jpg scan_box=1303,394,1679,527 size=700x248
2026-12-02 08:40:37 UTC  CROP  P08 P08_c01.jpg scan_box=1739,414,1872,480 size=700x347
2026-12-02 08:40:37 UTC  CROP  P10 P10_c01.jpg scan_box=1035,488,1326,646 size=700x380
2026-12-02 08:40:37 UTC  CROP  P11 P11_c01.jpg scan_box=1804,480,2118,622 size=700x317
2026-12-02 08:40:37 UTC  CROP  P11 P11_c02.jpg scan_box=900,613,1500,724 size=700x130
2026-12-02 08:40:37 UTC  CROP  P13 P13_c01.jpg scan_box=491,1048,753,1142 size=700x251
2026-12-02 08:40:38 UTC  CROP  P14 P14_c01.jpg scan_box=1395,1013,1512,1099 size=700x515
2026-12-02 08:40:38 UTC  CROP  P15 P15_c01.jpg scan_box=209,1171,514,1301 size=700x298
2026-12-02 08:40:38 UTC  CROP  P17 P17_c01.jpg scan_box=794,1267,966,1361 size=700x383
2026-12-02 08:40:38 UTC  CROP  P18 P18_c01.jpg scan_box=1128,1329,1579,1455 size=700x196
2026-12-02 08:40:38 UTC  CROP  P19 P19_c01.jpg scan_box=1605,1345,2037,1446 size=700x164
2026-12-02 08:40:38 UTC  CROP  P21 P21_c01.jpg scan_box=272,1725,429,1834 size=700x486
2026-12-02 08:40:39 UTC  CROP  P22 P22_c01.jpg scan_box=733,1694,859,1768 size=700x411
2026-12-02 08:40:39 UTC  CROP  P25 P25_c01.jpg scan_box=1626,2186,1896,2358 size=700x446
2026-12-02 08:40:39 UTC  CROP  P26 P26_c01.jpg scan_box=759,2343,953,2466 size=700x444
2026-12-02 08:40:39 UTC  CROP  P27 P27_c01.jpg scan_box=1254,2278,1607,2415 size=700x272
2026-12-02 08:40:39 UTC  CROP  P29 P29_c01.jpg scan_box=840,2684,1149,2861 size=700x401 on=G06
2026-12-02 08:40:39 UTC  CROP  P29 P29_c02.jpg scan_box=1134,2669,1461,2906 size=700x507 on=G06
2026-12-02 08:40:40 UTC  CROP  P30 P30_c01.jpg scan_box=1588,2676,2071,2870 size=700x281
2026-12-02 08:41:45 UTC  CROP  P27 P27_c02.jpg scan_box=829,2345,1560,2446 size=700x97 on=G05
2026-12-02 08:41:45 UTC  CROP  P17 P17_c02.jpg scan_box=872,1268,1162,1339 size=700x171 on=G04
2026-12-02 08:42:21 UTC  READINGS  places=21 letters=41 seen_sha256=835d8bda71c55f806b80061062e2e726a7f3b0b1cb19c16b513621bfcd6105c1
2026-12-02 08:44:28 UTC  APPLY  places=21 changed=8 page_sha256=e6b6169e56737a95b75186c88e68c1491ca289b1742e98a7baa50c698cb446f8 answers_sha256=52f25e06d60f365908203cca7e754116346a6517fc9771e12447dbef41ba284b unknown_commands=0
2026-12-02 08:44:28 UTC  DONE  all conditions hold
2026-12-02 08:55:14 UTC  APPLY  places=21 changed=8 page_sha256=4002ac98a67b4c00da7e10bdd974c169dcb0637cb785a01e9fbc6d853725c35f answers_sha256=ced72caf8e05d36ba7cd1c425607e280ed839ed6ca88da53dd5052aee5445f5a unknown_commands=0
2026-12-02 08:55:14 UTC  DONE  all conditions hold
2026-12-02 09:03:25 UTC  DONE  all conditions hold
```
