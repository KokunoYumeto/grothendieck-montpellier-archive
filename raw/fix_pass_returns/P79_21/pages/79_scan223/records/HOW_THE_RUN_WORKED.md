# How the run worked: P79_21_79_223

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_21_79_223

Page: cote 79, scan 223. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:35:08 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=29
2026-12-01 18:36:18 UTC  CROP  P01 P01_c01.jpg scan_box=165,74,312,161 size=700x414
2026-12-01 18:36:19 UTC  CROP  P02 P02_c01.jpg scan_box=171,122,672,234 size=700x156
2026-12-01 18:36:19 UTC  CROP  P04 P04_c01.jpg scan_box=636,204,806,351 size=700x605
2026-12-01 18:36:20 UTC  CROP  P04 P04_c02.jpg scan_box=817,265,1060,348 size=700x239
2026-12-01 18:36:21 UTC  CROP  P05 P05_c01.jpg scan_box=358,353,616,414 size=700x166
2026-12-01 18:36:22 UTC  CROP  P06 P06_c01.jpg scan_box=660,408,779,484 size=700x447
2026-12-01 18:36:23 UTC  CROP  P06 P06_c02.jpg scan_box=814,406,1171,504 size=700x192
2026-12-01 18:36:24 UTC  CROP  P07 P07_c01.jpg scan_box=1231,540,1417,676 size=700x512
2026-12-01 18:36:25 UTC  CROP  P08 P08_c01.jpg scan_box=226,634,957,732 size=700x94
2026-12-01 18:36:26 UTC  CROP  P09 P09_c01.jpg scan_box=235,796,407,880 size=700x342
2026-12-01 18:36:26 UTC  CROP  P11 P11_c01.jpg scan_box=929,752,1308,857 size=700x194
2026-12-01 18:36:27 UTC  CROP  P12 P12_c01.jpg scan_box=1375,756,1641,825 size=700x182
2026-12-01 18:36:28 UTC  CROP  P15 P15_c01.jpg scan_box=951,937,1580,1048 size=700x124
2026-12-01 18:36:29 UTC  CROP  P18 P18_c01.jpg scan_box=16,1166,1059,1485 size=700x214
2026-12-01 18:36:30 UTC  CROP  P18 P18_c02.jpg scan_box=1038,1109,1645,1485 size=700x434
2026-12-01 18:36:32 UTC  CROP  P19 P19_c01.jpg scan_box=1483,1542,1566,1602 size=700x506
2026-12-01 18:36:33 UTC  CROP  P20 P20_c01.jpg scan_box=298,1650,500,1738 size=700x305
2026-12-01 18:36:34 UTC  CROP  P21 P21_c01.jpg scan_box=1362,1677,1491,1772 size=700x516
2026-12-01 18:36:35 UTC  CROP  P22 P22_c01.jpg scan_box=1468,1766,1564,1827 size=700x445
2026-12-01 18:36:36 UTC  CROP  P23 P23_c01.jpg scan_box=717,1877,863,1970 size=700x446
2026-12-01 18:36:37 UTC  CROP  P25 P25_c01.jpg scan_box=328,1956,1376,2065 size=700x73
2026-12-01 18:36:38 UTC  CROP  P26 P26_c01.jpg scan_box=1122,2014,1509,2119 size=700x190
2026-12-01 18:36:39 UTC  CROP  P27 P27_c01.jpg scan_box=716,2099,1098,2201 size=700x187
2026-12-01 18:36:40 UTC  CROP  P28 P28_c01.jpg scan_box=728,2165,1024,2286 size=700x286
2026-12-01 18:36:42 UTC  CROP  P28 P28_c02.jpg scan_box=1048,2113,1269,2239 size=700x399
2026-12-01 18:36:43 UTC  CROP  P29 P29_c01.jpg scan_box=716,2262,1672,2358 size=700x70
2026-12-01 18:36:44 UTC  CROP  P30 P30_c01.jpg scan_box=14,281,238,705 size=370x700 on=G01
2026-12-01 18:36:46 UTC  CROP  P31 P31_c01.jpg scan_box=609,155,1070,344 size=700x287 on=G01
2026-12-01 18:37:37 UTC  CROP  P11 P11_c02.jpg scan_box=953,812,1301,865 size=700x107
2026-12-01 18:37:37 UTC  CROP  P28 P28_c03.jpg scan_box=900,2155,1061,2242 size=700x378
2026-12-01 18:37:38 UTC  CROP  P18 P18_c03.jpg scan_box=20,1365,232,1461 size=700x317
2026-12-01 18:38:41 UTC  READINGS  places=24 letters=47 seen_sha256=e4b13b56dd04f675f2fe8dd38e34a99b3aa7e642eef799b81ce8e37c452a7e62
2026-12-01 18:41:56 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-01 18:42:04 UTC  APPLY  places=24 changed=8 page_sha256=ebdb9c96df5a9b5f8cd1711d0059909c610647f49710d400b72c607112c9fdb9 answers_sha256=d61ae922e55aed59f95e64ac2c9f3f16c1e1ab7934fd6d9f54b8b7978009350c unknown_commands=0
2026-12-01 18:42:05 UTC  DONE  all conditions hold
2026-12-02 08:04:39 UTC  CROP  P27 P27_c02.jpg scan_box=1128,2095,1372,2150 size=700x158 on=G04
2026-12-02 08:05:59 UTC  APPLY  places=24 changed=8 page_sha256=ebdb9c96df5a9b5f8cd1711d0059909c610647f49710d400b72c607112c9fdb9 answers_sha256=935cd639ca75fcc96b4e71cb46ec4fbb9d670b5bf3b5ac07f62b89f3c7575454 unknown_commands=0
2026-12-02 08:05:59 UTC  DONE  all conditions hold
2026-12-02 08:28:34 UTC  APPLY  places=24 changed=8 page_sha256=ebdb9c96df5a9b5f8cd1711d0059909c610647f49710d400b72c607112c9fdb9 answers_sha256=da9002ef34befad2911742dee3d9c77b18aa55240b2cee8130d12cd124ff18c0 unknown_commands=0
2026-12-02 08:28:35 UTC  DONE  all conditions hold
2026-12-02 08:29:58 UTC  APPLY  places=24 changed=9 page_sha256=e498506c4a4ede4e5f9d464c95fb63a45030a73456ffd370a7ccc24ffee1680e answers_sha256=8be4c0477b7ab7e5cf4d29c8323c4ff728ca064e90c50fcadbef4358573aa481 unknown_commands=0
2026-12-02 08:29:58 UTC  DONE  all conditions hold
2026-12-02 08:34:03 UTC  DONE  all conditions hold
```
