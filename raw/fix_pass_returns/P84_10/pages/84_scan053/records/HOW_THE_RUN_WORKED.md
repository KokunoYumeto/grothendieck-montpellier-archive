# How the run worked: P84_10_84_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_10_84_053

Page: cote 84, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:42 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=18
2026-12-02 07:59:08 UTC  CROP  P01 P01_c01.jpg scan_box=815,57,1170,138 size=700x160
2026-12-02 07:59:08 UTC  CROP  P02 P02_c01.jpg scan_box=1058,268,1195,361 size=700x475
2026-12-02 07:59:08 UTC  CROP  P03 P03_c01.jpg scan_box=458,490,773,722 size=700x516
2026-12-02 07:59:08 UTC  CROP  P04 P04_c01.jpg scan_box=278,878,622,1040 size=700x330
2026-12-02 07:59:08 UTC  CROP  P04 P04_c02.jpg scan_box=945,933,1223,1083 size=700x378
2026-12-02 07:59:09 UTC  CROP  P05 P05_c01.jpg scan_box=311,1175,667,1300 size=700x246
2026-12-02 07:59:09 UTC  CROP  P06 P06_c01.jpg scan_box=515,1313,995,1460 size=700x214
2026-12-02 07:59:09 UTC  CROP  P07 P07_c01.jpg scan_box=235,1469,433,1573 size=700x368
2026-12-02 07:59:09 UTC  CROP  P08 P08_c01.jpg scan_box=814,1443,1310,1528 size=700x120
2026-12-02 07:59:09 UTC  CROP  P09 P09_c01.jpg scan_box=1038,1549,1172,1624 size=700x392
2026-12-02 07:59:09 UTC  CROP  P11 P11_c01.jpg scan_box=1451,1521,1551,1583 size=700x434
2026-12-02 07:59:09 UTC  CROP  P12 P12_c01.jpg scan_box=239,1700,399,1780 size=700x350
2026-12-02 07:59:09 UTC  CROP  P13 P13_c01.jpg scan_box=1077,1701,1272,1860 size=700x571
2026-12-02 07:59:10 UTC  CROP  P14 P14_c01.jpg scan_box=776,1884,1114,1992 size=700x224
2026-12-02 07:59:10 UTC  CROP  P15 P15_c01.jpg scan_box=848,2062,1102,2162 size=700x276
2026-12-02 07:59:10 UTC  CROP  P16 P16_c01.jpg scan_box=982,2154,1241,2245 size=700x246
2026-12-02 07:59:10 UTC  CROP  P17 P17_c01.jpg scan_box=1299,2181,1652,2271 size=700x178
2026-12-02 07:59:10 UTC  CROP  P18 P18_c01.jpg scan_box=576,2253,964,2360 size=700x193
2026-12-02 07:59:10 UTC  CROP  P19 P19_c01.jpg scan_box=1434,2106,1662,2254 size=700x454
2026-12-02 08:01:07 UTC  READINGS  places=19 letters=37 seen_sha256=5411c8def36f08d678ad15a7506126292acf0e56f3cae1b468896ca92a9e50c7
2026-12-02 08:01:53 UTC  CROP  P04 P04_c03.jpg scan_box=565,852,967,958 size=700x185
2026-12-02 08:01:53 UTC  CROP  P13 P13_c02.jpg scan_box=911,1649,1072,1795 size=700x635
2026-12-02 08:01:53 UTC  CROP  P19 P19_c02.jpg scan_box=1384,2181,1540,2298 size=700x525 on=G05
2026-12-02 08:04:13 UTC  APPLY  places=19 changed=11 page_sha256=cff9bf09dad30f07f0e771b10b01fbe7d11b323440a8c99c1b620e39eacf21e5 answers_sha256=ab48cbccc0a682c0b5110e3f14926052c36ada6ed1b93796786cf9d949f3057e unknown_commands=0
2026-12-02 08:04:13 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:05:07 UTC  CROP  P10 P10_c01.jpg scan_box=1210,1536,1418,1622 size=700x289
2026-12-02 08:05:33 UTC  APPLY  places=19 changed=11 page_sha256=cff9bf09dad30f07f0e771b10b01fbe7d11b323440a8c99c1b620e39eacf21e5 answers_sha256=d8fe32cba0465fa471d39ea5cafcda497aa70a35c58758b95d92826fdf0aec3d unknown_commands=0
2026-12-02 08:05:33 UTC  DONE  all conditions hold
2026-12-02 08:35:11 UTC  DONE  all conditions hold
```
