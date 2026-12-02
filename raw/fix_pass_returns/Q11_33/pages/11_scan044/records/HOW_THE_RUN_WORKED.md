# How the run worked: Q11_33_11_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_33_11_044

Page: cote 11, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:12 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=28
2026-12-02 12:28:31 UTC  CROP  P01 P01_c01.jpg scan_box=1080,99,1288,145 size=700x155
2026-12-02 12:28:31 UTC  CROP  P02 P02_c01.jpg scan_box=417,184,647,244 size=700x183
2026-12-02 12:28:32 UTC  CROP  P03 P03_c01.jpg scan_box=1274,170,1613,262 size=700x190
2026-12-02 12:28:32 UTC  CROP  P05 P05_c01.jpg scan_box=1181,261,1307,304 size=700x239
2026-12-02 12:28:32 UTC  CROP  P06 P06_c01.jpg scan_box=1304,393,1379,449 size=700x523
2026-12-02 12:28:32 UTC  CROP  P07 P07_c01.jpg scan_box=1405,403,1477,446 size=700x418
2026-12-02 12:28:33 UTC  CROP  P08 P08_c01.jpg scan_box=858,483,1017,560 size=700x339
2026-12-02 12:28:33 UTC  CROP  P10 P10_c01.jpg scan_box=1064,564,1300,630 size=700x196
2026-12-02 12:28:33 UTC  CROP  P12 P12_c01.jpg scan_box=817,786,918,884 size=700x679
2026-12-02 12:28:33 UTC  CROP  P13 P13_c01.jpg scan_box=1154,899,1298,975 size=700x369
2026-12-02 12:28:34 UTC  CROP  P14 P14_c01.jpg scan_box=1015,1071,1117,1132 size=700x419
2026-12-02 12:28:34 UTC  CROP  P15 P15_c01.jpg scan_box=963,1264,1097,1320 size=700x293
2026-12-02 12:28:34 UTC  CROP  P16 P16_c01.jpg scan_box=1397,1400,1552,1471 size=700x321
2026-12-02 12:28:34 UTC  CROP  P17 P17_c01.jpg scan_box=513,1572,933,1657 size=700x142
2026-12-02 12:28:35 UTC  CROP  P17 P17_c02.jpg scan_box=1231,1574,1429,1643 size=700x244
2026-12-02 12:28:35 UTC  CROP  P19 P19_c01.jpg scan_box=955,1662,1227,1721 size=700x152
2026-12-02 12:28:35 UTC  CROP  P20 P20_c01.jpg scan_box=1255,1651,1596,1716 size=700x133
2026-12-02 12:28:35 UTC  CROP  P21 P21_c01.jpg scan_box=647,1733,784,1807 size=700x378
2026-12-02 12:28:36 UTC  CROP  P21 P21_c02.jpg scan_box=1405,1717,1527,1796 size=700x453
2026-12-02 12:28:36 UTC  CROP  P22 P22_c01.jpg scan_box=425,1883,626,1959 size=700x265
2026-12-02 12:28:36 UTC  CROP  P23 P23_c01.jpg scan_box=1085,1950,1214,2006 size=700x304
2026-12-02 12:28:37 UTC  CROP  P26 P26_c01.jpg scan_box=594,2041,786,2112 size=700x259
2026-12-02 12:28:37 UTC  CROP  P27 P27_c01.jpg scan_box=1500,2042,1621,2101 size=700x341
2026-12-02 12:28:37 UTC  CROP  P28 P28_c01.jpg scan_box=951,2103,1271,2178 size=700x164
2026-12-02 12:29:58 UTC  READINGS  places=23 letters=37 seen_sha256=a1254d0d4ed666136bf13b31742f841474e090a1db34358773ab28847dca2a72
2026-12-02 12:31:55 UTC  APPLY  places=23 changed=15 page_sha256=69c4c98af79c2ca75acf3feb3d77cd4780bf2011df14360528989465d1de4d8d answers_sha256=8ffc858e52467f7eb8b2b7bdff749bb81db6579db7a589ad1a2153ceee2b78ec unknown_commands=0
2026-12-02 12:31:55 UTC  DONE  all conditions hold
2026-12-02 12:53:01 UTC  APPLY  places=23 changed=15 page_sha256=aebb23a6b963c09f53e8ee8faa989d9d891640e2f7a8fe58334cbd3496b34ece answers_sha256=4c5e434970cd3887223971b65e42d17b9745c5829c63be5486043d28fdbcd100 unknown_commands=0
2026-12-02 12:53:01 UTC  DONE  all conditions hold
2026-12-02 12:55:34 UTC  APPLY  places=23 changed=15 page_sha256=aebb23a6b963c09f53e8ee8faa989d9d891640e2f7a8fe58334cbd3496b34ece answers_sha256=b16b3d666da2d8aae06124a4c589d997c3bce29374de684cdfb9903abeeb3459 unknown_commands=0
2026-12-02 12:55:34 UTC  DONE  all conditions hold
2026-12-02 12:56:00 UTC  DONE  all conditions hold
```
