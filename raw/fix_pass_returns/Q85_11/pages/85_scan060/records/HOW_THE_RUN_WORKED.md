# How the run worked: Q85_11_85_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_11_85_060

Page: cote 85, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 12:47:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:56 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=26
2026-12-02 12:26:00 UTC  CROP  P01 P01_c01.jpg scan_box=832,56,1173,131 size=700x154
2026-12-02 12:26:00 UTC  CROP  P01 P01_c02.jpg scan_box=944,126,1255,256 size=700x293
2026-12-02 12:26:01 UTC  CROP  P01 P01_c03.jpg scan_box=965,257,1445,344 size=700x127
2026-12-02 12:26:01 UTC  CROP  P01 P01_c04.jpg scan_box=597,423,1034,506 size=700x133
2026-12-02 12:26:01 UTC  CROP  P04 P04_c01.jpg scan_box=1280,526,1529,605 size=700x222
2026-12-02 12:26:01 UTC  CROP  P08 P08_c01.jpg scan_box=943,792,1482,914 size=700x158
2026-12-02 12:26:01 UTC  CROP  P10 P10_c01.jpg scan_box=364,901,588,1015 size=700x356
2026-12-02 12:26:02 UTC  CROP  P12 P12_c01.jpg scan_box=1103,980,1383,1068 size=700x220
2026-12-02 12:26:02 UTC  CROP  P14 P14_c01.jpg scan_box=1408,1048,1613,1107 size=700x201
2026-12-02 12:26:02 UTC  CROP  P15 P15_c01.jpg scan_box=430,1095,944,1222 size=700x173
2026-12-02 12:26:02 UTC  CROP  P16 P16_c01.jpg scan_box=346,1321,541,1418 size=700x348
2026-12-02 12:26:03 UTC  CROP  P16 P16_c02.jpg scan_box=591,1312,836,1415 size=700x294
2026-12-02 12:26:03 UTC  CROP  P17 P17_c01.jpg scan_box=1193,1380,1375,1483 size=700x396
2026-12-02 12:26:03 UTC  CROP  P20 P20_c01.jpg scan_box=1015,1735,1201,1840 size=700x395
2026-12-02 12:26:03 UTC  CROP  P22 P22_c01.jpg scan_box=326,2089,715,2193 size=700x187
2026-12-02 12:26:04 UTC  CROP  P23 P23_c01.jpg scan_box=517,2182,674,2264 size=700x366
2026-12-02 12:26:04 UTC  CROP  P24 P24_c01.jpg scan_box=745,2148,1085,2270 size=700x251
2026-12-02 12:26:04 UTC  CROP  P25 P25_c01.jpg scan_box=1082,2135,1336,2265 size=700x358
2026-12-02 12:26:04 UTC  CROP  P26 P26_c01.jpg scan_box=674,2248,915,2345 size=700x282
2026-12-02 12:26:05 UTC  CROP  P26 P26_c02.jpg scan_box=914,2254,1199,2351 size=700x238
2026-12-02 12:27:42 UTC  READINGS  places=15 letters=30 seen_sha256=5cbaf54aac83dc7ecd3fe9c9c657dc14618a09f4e1915d261496615d909d1b57
2026-12-02 12:30:27 UTC  APPLY  places=15 changed=7 page_sha256=d482389e77fe679d6554315b90c46ab1f2e907b673f7184005a59babb720d343 answers_sha256=e9267a737df21234fa6327de0644280bffdb41958ace492b42c71711eeedcaa7 unknown_commands=0
2026-12-02 12:30:28 UTC  DONE  all conditions hold
2026-12-02 12:47:58 UTC  DONE  all conditions hold
```
