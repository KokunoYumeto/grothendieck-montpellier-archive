# How the run worked: P79_09_79_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_09_79_165

Page: cote 79, scan 165. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 4 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:00:40 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=18
2026-12-02 08:01:16 UTC  CROP  P01 P01_c01.jpg scan_box=512,136,933,223 size=700x145
2026-12-02 08:01:17 UTC  CROP  P02 P02_c01.jpg scan_box=312,242,621,322 size=700x181
2026-12-02 08:01:17 UTC  CROP  P04 P04_c01.jpg scan_box=554,440,845,516 size=700x183
2026-12-02 08:01:17 UTC  CROP  P04 P04_c02.jpg scan_box=554,535,822,635 size=700x261
2026-12-02 08:01:17 UTC  CROP  P04 P04_c03.jpg scan_box=1033,526,1506,674 size=700x219
2026-12-02 08:01:17 UTC  CROP  P07 P07_c01.jpg scan_box=627,918,787,1017 size=700x433
2026-12-02 08:01:17 UTC  CROP  P15 P15_c01.jpg scan_box=557,1567,726,1657 size=700x373
2026-12-02 08:01:17 UTC  CROP  P15 P15_c02.jpg scan_box=932,1519,1323,1631 size=700x201
2026-12-02 08:01:18 UTC  CROP  P17 P17_c01.jpg scan_box=534,1765,719,1882 size=700x443
2026-12-02 08:01:18 UTC  CROP  P17 P17_c02.jpg scan_box=1006,1681,1121,1800 size=676x700
2026-12-02 08:01:18 UTC  CROP  P17 P17_c03.jpg scan_box=1135,1774,1563,1893 size=700x195
2026-12-02 08:01:18 UTC  CROP  P18 P18_c01.jpg scan_box=688,1978,1121,2083 size=700x170
2026-12-02 08:01:18 UTC  CROP  P18 P18_c02.jpg scan_box=723,2091,1163,2174 size=700x132
2026-12-02 08:01:18 UTC  CROP  P20 P20_c01.jpg scan_box=140,2174,224,2245 size=700x592
2026-12-02 08:01:18 UTC  CROP  P24 P24_c01.jpg scan_box=210,2128,270,2172 size=700x513
2026-12-02 08:01:19 UTC  CROP  P26 P26_c01.jpg scan_box=296,2158,369,2210 size=700x499
2026-12-02 08:01:19 UTC  CROP  P28 P28_c01.jpg scan_box=210,2204,286,2251 size=700x433
2026-12-02 08:01:19 UTC  CROP  P30 P30_c01.jpg scan_box=244,2251,302,2295 size=700x531
2026-12-02 08:01:19 UTC  CROP  P31 P31_c01.jpg scan_box=243,2152,291,2205 size=634x700
2026-12-02 08:02:48 UTC  READINGS  places=19 letters=38 seen_sha256=df1749c7d8b3cbc94c76ac997392b872363b129bf2272a5df61edbf3ab556cf0
2026-12-02 08:03:24 UTC  CROP  P17 P17_c04.jpg scan_box=1282,1659,1439,1731 size=700x321
2026-12-02 08:03:24 UTC  CROP  P31 P31_c02.jpg scan_box=225,2248,289,2302 size=700x591
2026-12-02 08:06:00 UTC  APPLY  places=19 changed=4 page_sha256=bd5a90d34029a13223ad5cd073b10891176e3d9191e2fbd4e02ec4d0ac279ff9 answers_sha256=5678792fa55a23943fa19063e745174207f3332a30788ca27d16162e5cf3220e unknown_commands=0
2026-12-02 08:06:00 UTC  DONE  all conditions hold
2026-12-02 08:32:30 UTC  DONE  all conditions hold
```
