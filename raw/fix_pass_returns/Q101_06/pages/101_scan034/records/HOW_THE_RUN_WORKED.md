# How the run worked: Q101_06_101_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_06_101_034

Page: cote 101, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:20:15 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=27
2026-12-02 09:21:14 UTC  CROP  P05 P05_c01.jpg scan_box=771,313,1244,413 size=700x148
2026-12-02 09:21:14 UTC  CROP  P06 P06_c01.jpg scan_box=812,408,1291,488 size=700x117
2026-12-02 09:21:15 UTC  CROP  P08 P08_c01.jpg scan_box=1521,511,1643,591 size=700x459
2026-12-02 09:21:15 UTC  CROP  P10 P10_c01.jpg scan_box=1424,605,1646,688 size=700x262
2026-12-02 09:21:15 UTC  CROP  P11 P11_c01.jpg scan_box=586,694,706,751 size=700x332
2026-12-02 09:21:15 UTC  CROP  P12 P12_c01.jpg scan_box=793,699,1206,774 size=700x127
2026-12-02 09:21:16 UTC  CROP  P13 P13_c01.jpg scan_box=340,816,763,966 size=700x248
2026-12-02 09:21:16 UTC  CROP  P15 P15_c01.jpg scan_box=378,1343,1105,1481 size=700x133
2026-12-02 09:21:16 UTC  CROP  P16 P16_c01.jpg scan_box=538,1630,1023,1763 size=700x192
2026-12-02 09:21:16 UTC  CROP  P17 P17_c01.jpg scan_box=554,1520,1012,1636 size=700x177
2026-12-02 09:21:16 UTC  CROP  P18 P18_c01.jpg scan_box=1019,1628,1679,1753 size=700x133
2026-12-02 09:21:17 UTC  CROP  P19 P19_c01.jpg scan_box=420,1739,876,1821 size=700x126
2026-12-02 09:21:17 UTC  CROP  P20 P20_c01.jpg scan_box=427,1816,607,1910 size=700x366
2026-12-02 09:21:17 UTC  CROP  P21 P21_c01.jpg scan_box=588,1807,1250,1905 size=700x104
2026-12-02 09:21:17 UTC  CROP  P23 P23_c01.jpg scan_box=601,1977,952,2061 size=700x168
2026-12-02 09:21:17 UTC  CROP  P24 P24_c01.jpg scan_box=1297,2028,1710,2131 size=700x175
2026-12-02 09:21:18 UTC  CROP  P26 P26_c01.jpg scan_box=451,2112,566,2209 size=700x590
2026-12-02 09:21:51 UTC  CROP  P23 P23_c02.jpg scan_box=989,1972,1388,2050 size=700x137
2026-12-02 09:21:51 UTC  CROP  P12 P12_c02.jpg scan_box=952,711,1033,763 size=700x449
2026-12-02 09:21:51 UTC  CROP  P20 P20_c02.jpg scan_box=1090,1715,1668,1803 size=700x107
2026-12-02 09:21:52 UTC  CROP  P28 P28_c01.jpg scan_box=43,2085,181,2207 size=700x619
2026-12-02 09:22:53 UTC  READINGS  places=19 letters=38 seen_sha256=cf5366433c0ebb4238f59b9f4eef57cb69e62157ba635823fc5d1ebea26144cd
2026-12-02 09:23:10 UTC  CROP  P16 P16_c02.jpg scan_box=569,1408,1300,1506 size=700x94
2026-12-02 09:23:11 UTC  CROP  P15 P15_c02.jpg scan_box=1310,1250,1702,1330 size=700x143
2026-12-02 09:25:15 UTC  APPLY  places=19 changed=3 page_sha256=9084cf052460b761271d3436ba9602b1ce50b719b7bedc47cc172fcef777c347 answers_sha256=35284896494a9e8bdc6c1423836c69f0892aa3d5f3b3f3e199b67dd1c739db4a unknown_commands=0
2026-12-02 09:25:15 UTC  DONE  all conditions hold
2026-12-02 09:43:31 UTC  DONE  all conditions hold
```
