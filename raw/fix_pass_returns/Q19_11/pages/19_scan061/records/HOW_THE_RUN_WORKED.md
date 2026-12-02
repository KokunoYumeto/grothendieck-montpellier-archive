# How the run worked: Q19_11_19_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_11_19_061

Page: cote 19, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 6 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:11 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=41
2026-12-02 08:40:34 UTC  CROP  P01 P01_c01.jpg scan_box=196,55,238,103 size=612x700
2026-12-02 08:40:34 UTC  CROP  P02 P02_c01.jpg scan_box=292,55,369,115 size=700x545
2026-12-02 08:40:34 UTC  CROP  P03 P03_c01.jpg scan_box=407,53,526,113 size=700x353
2026-12-02 08:40:34 UTC  CROP  P04 P04_c01.jpg scan_box=513,124,668,195 size=700x321
2026-12-02 08:40:35 UTC  CROP  P06 P06_c01.jpg scan_box=1073,76,1208,168 size=700x477
2026-12-02 08:40:35 UTC  CROP  P07 P07_c01.jpg scan_box=1328,113,1494,231 size=700x498
2026-12-02 08:40:35 UTC  CROP  P08 P08_c01.jpg scan_box=1469,119,1615,199 size=700x384
2026-12-02 08:40:35 UTC  CROP  P10 P10_c01.jpg scan_box=784,211,915,267 size=700x299
2026-12-02 08:40:35 UTC  CROP  P12 P12_c01.jpg scan_box=1477,216,1665,275 size=700x220
2026-12-02 08:40:36 UTC  CROP  P13 P13_c01.jpg scan_box=356,277,522,357 size=700x337
2026-12-02 08:40:36 UTC  CROP  P14 P14_c01.jpg scan_box=549,281,725,354 size=700x290
2026-12-02 08:40:36 UTC  CROP  P15 P15_c01.jpg scan_box=1077,283,1175,355 size=700x514
2026-12-02 08:40:36 UTC  CROP  P16 P16_c01.jpg scan_box=221,488,536,568 size=700x178
2026-12-02 08:40:36 UTC  CROP  P17 P17_c01.jpg scan_box=1172,477,1336,540 size=700x269
2026-12-02 08:40:36 UTC  CROP  P18 P18_c01.jpg scan_box=777,575,1021,642 size=700x192
2026-12-02 08:40:37 UTC  CROP  P22 P22_c01.jpg scan_box=243,877,552,965 size=700x199
2026-12-02 08:40:37 UTC  CROP  P23 P23_c01.jpg scan_box=549,865,647,942 size=700x550
2026-12-02 08:40:37 UTC  CROP  P26 P26_c01.jpg scan_box=1284,1031,1567,1107 size=700x188
2026-12-02 08:40:37 UTC  CROP  P28 P28_c01.jpg scan_box=257,1394,404,1447 size=700x252
2026-12-02 08:40:37 UTC  CROP  P29 P29_c01.jpg scan_box=664,1414,779,1518 size=700x633
2026-12-02 08:40:37 UTC  CROP  P29 P29_c02.jpg scan_box=854,1388,992,1511 size=700x624
2026-12-02 08:40:38 UTC  CROP  P30 P30_c01.jpg scan_box=545,1532,789,1600 size=700x195
2026-12-02 08:40:38 UTC  CROP  P31 P31_c01.jpg scan_box=999,1503,1187,1571 size=700x253
2026-12-02 08:40:38 UTC  CROP  P32 P32_c01.jpg scan_box=384,1585,833,1643 size=700x90
2026-12-02 08:40:38 UTC  CROP  P32 P32_c02.jpg scan_box=911,1564,1267,1618 size=700x106
2026-12-02 08:40:38 UTC  CROP  P32 P32_c03.jpg scan_box=383,1625,502,1687 size=700x365
2026-12-02 08:40:38 UTC  CROP  P35 P35_c01.jpg scan_box=856,1676,923,1742 size=700x690
2026-12-02 08:40:38 UTC  CROP  P36 P36_c01.jpg scan_box=979,1671,1055,1735 size=700x589
2026-12-02 08:40:39 UTC  CROP  P37 P37_c01.jpg scan_box=681,1821,785,1931 size=662x700
2026-12-02 08:40:39 UTC  CROP  P37 P37_c02.jpg scan_box=870,1809,996,1931 size=700x678
2026-12-02 08:40:39 UTC  CROP  P38 P38_c01.jpg scan_box=447,1945,716,2005 size=700x156
2026-12-02 08:40:39 UTC  CROP  P39 P39_c01.jpg scan_box=905,1941,1003,2013 size=700x514
2026-12-02 08:40:39 UTC  CROP  P40 P40_c01.jpg scan_box=1339,1933,1423,1983 size=700x417
2026-12-02 08:41:33 UTC  CROP  P32 P32_c04.jpg scan_box=858,1565,1241,1618 size=700x97
2026-12-02 08:41:33 UTC  CROP  P30 P30_c02.jpg scan_box=845,1536,941,1587 size=700x372
2026-12-02 08:42:15 UTC  READINGS  places=29 letters=57 seen_sha256=c6d203ad22d51db82768d8a699cb4502023a840e6876908bafcaf6e09ccbfa26
2026-12-02 08:45:17 UTC  APPLY  places=29 changed=10 page_sha256=64e890d270c6b66014c3d6ac4c59cbabe2fc324884ec8d0cabda3ab140f9639a answers_sha256=915cbaf85035e84df671d718b0d308ea3f912dd7c0df02ac7d904c36d6a691cd unknown_commands=0
2026-12-02 08:45:17 UTC  DONE  all conditions hold
2026-12-02 09:06:02 UTC  APPLY  places=29 changed=10 page_sha256=64e890d270c6b66014c3d6ac4c59cbabe2fc324884ec8d0cabda3ab140f9639a answers_sha256=d6a6b63abbbec2c8123c43141e3b4948e7b24391778678977b17efb4871542a5 unknown_commands=0
2026-12-02 09:06:02 UTC  DONE  all conditions hold
2026-12-02 09:07:01 UTC  DONE  all conditions hold
```
