# How the run worked: Q62_10_62_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_10_62_009

Page: cote 62, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:45 UTC  PLACES  places=17 pictures=2 his=0 placed_by_map=22
2026-12-02 11:42:38 UTC  CROP  P01 P01_c01.jpg scan_box=527,283,891,366 size=700x160
2026-12-02 11:42:38 UTC  CROP  P04 P04_c01.jpg scan_box=663,526,1136,657 size=700x194
2026-12-02 11:42:38 UTC  CROP  P05 P05_c01.jpg scan_box=297,654,645,771 size=700x235
2026-12-02 11:42:38 UTC  CROP  P06 P06_c01.jpg scan_box=309,768,615,879 size=700x254
2026-12-02 11:42:39 UTC  CROP  P06 P06_c02.jpg scan_box=713,752,1082,867 size=700x218
2026-12-02 11:42:39 UTC  CROP  P08 P08_c01.jpg scan_box=329,896,823,1101 size=700x290
2026-12-02 11:42:39 UTC  CROP  P09 P09_c01.jpg scan_box=1095,946,1390,1031 size=700x202
2026-12-02 11:42:39 UTC  CROP  P11 P11_c01.jpg scan_box=859,1028,1462,1151 size=700x143
2026-12-02 11:42:39 UTC  CROP  P15 P15_c01.jpg scan_box=395,1443,543,1527 size=700x397
2026-12-02 11:42:40 UTC  CROP  P16 P16_c01.jpg scan_box=1009,1487,1662,1635 size=700x159
2026-12-02 11:42:40 UTC  CROP  P17 P17_c01.jpg scan_box=613,1651,1044,1788 size=700x223
2026-12-02 11:42:40 UTC  CROP  P18 P18_c01.jpg scan_box=1167,1633,1274,1740 size=700x700
2026-12-02 11:42:40 UTC  CROP  P19 P19_c01.jpg scan_box=1375,1575,1662,1674 size=700x241
2026-12-02 11:42:40 UTC  CROP  P20 P20_c01.jpg scan_box=747,1725,1182,1864 size=700x224
2026-12-02 11:42:40 UTC  CROP  P21 P21_c01.jpg scan_box=989,1783,1622,1928 size=700x160
2026-12-02 11:42:41 UTC  CROP  P22 P22_c01.jpg scan_box=705,2003,1034,2112 size=700x232
2026-12-02 11:42:41 UTC  CROP  P22 P22_c02.jpg scan_box=1013,2009,1516,2102 size=700x129
2026-12-02 11:42:41 UTC  CROP  P25 P25_c01.jpg scan_box=109,1815,307,2006 size=700x675 on=G02
2026-12-02 11:42:41 UTC  CROP  P26 P26_c01.jpg scan_box=533,2055,825,2154 size=700x237 on=G02
2026-12-02 11:44:21 UTC  CROP  P25 P25_c02.jpg scan_box=913,2077,1382,2156 size=700x118 on=G02
2026-12-02 11:44:22 UTC  CROP  P26 P26_c02.jpg scan_box=1279,2065,1664,2156 size=700x165 on=G02
2026-12-02 11:44:22 UTC  CROP  P22 P22_c03.jpg scan_box=891,1933,1518,2024 size=700x102
2026-12-02 11:44:22 UTC  CROP  P15 P15_c02.jpg scan_box=653,1413,1144,1517 size=700x148
2026-12-02 11:44:22 UTC  CROP  P22 P22_c04.jpg scan_box=1223,1649,1666,1800 size=700x239
2026-12-02 11:45:16 UTC  CROP  P25 P25_c03.jpg scan_box=19,1116,323,1329 size=700x490 on=page.jpg
2026-12-02 11:45:46 UTC  READINGS  places=17 letters=34 seen_sha256=5e5e345c8cf03cd23ac75a62286437329e9a15f27dc4090c43f775b8e1738aea
2026-12-02 11:48:47 UTC  CROP  X01 X01_c01.jpg scan_box=661,1419,1122,1507 size=700x134 on=G02
2026-12-02 11:51:26 UTC  APPLY  places=17 changed=5 page_sha256=b8654b6e57dea49bea183d42fbe7898bbebdae503c91158ba5b7317e16b0258c answers_sha256=b9743fff5aa88c3c60fe5d089d149f7b6e325f9b321efacd30d86d6d589fa8a4 unknown_commands=0
2026-12-02 11:51:26 UTC  DONE  all conditions hold
2026-12-02 11:53:28 UTC  APPLY  places=17 changed=5 page_sha256=266d0e5daa9debf3b68723c473dd4f2abb8feeedfb78138926ca1346ab7f9710 answers_sha256=20bc2be58f6dd8a6c09829643ecf59befce2f363b53c2bf9d0b214a141deb098 unknown_commands=0
2026-12-02 11:53:28 UTC  DONE  all conditions hold
2026-12-02 12:09:59 UTC  DONE  all conditions hold
```
