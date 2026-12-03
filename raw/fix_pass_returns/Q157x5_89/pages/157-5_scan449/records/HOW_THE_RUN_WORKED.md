# How the run worked: Q157x5_89_157-5_449

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_89_157-5_449

Page: cote 157-5, scan 449. Written by tools/done.py from out/progress.log, 2026-12-03 17:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:18:36 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=20
2026-12-03 17:19:48 UTC  CROP  P01 P01_c01.jpg scan_box=261,389,624,520 size=700x253
2026-12-03 17:19:48 UTC  CROP  P05 P05_c01.jpg scan_box=706,816,1036,951 size=700x286
2026-12-03 17:19:48 UTC  CROP  P13 P13_c01.jpg scan_box=922,1228,1592,1367 size=700x145
2026-12-03 17:19:48 UTC  CROP  P14 P14_c01.jpg scan_box=272,1494,530,1586 size=700x250
2026-12-03 17:19:48 UTC  CROP  P17 P17_c01.jpg scan_box=426,2039,611,2121 size=700x310 on=G03
2026-12-03 17:19:49 UTC  CROP  P18 P18_c01.jpg scan_box=904,1987,1600,2163 size=700x177
2026-12-03 17:19:49 UTC  CROP  P19 P19_c01.jpg scan_box=1252,2098,1608,2193 size=700x187
2026-12-03 17:19:49 UTC  CROP  P20 P20_c01.jpg scan_box=370,2180,1043,2343 size=700x170
2026-12-03 17:19:49 UTC  CROP  P21 P21_c01.jpg scan_box=17,1551,619,2248 size=605x700
2026-12-03 17:21:07 UTC  CROP  P18 P18_c02.jpg scan_box=232,2117,644,2297 size=700x306 on=M01
2026-12-03 17:21:07 UTC  CROP  P20 P20_c02.jpg scan_box=985,2092,1656,2353 size=700x272 on=M01
2026-12-03 17:22:52 UTC  READINGS  places=9 letters=9 seen_sha256=f0ebdb255dc6d30d7967e8044b0d0d1095fb407049dbfa578b628e7b5256e3ce
2026-12-03 17:24:55 UTC  CROP-REFUSED  P01 used=11 cap=11
2026-12-03 17:27:16 UTC  APPLY  places=9 changed=7 page_sha256=3d8839cc5deb720e08c5d189ca4967055feee76cca93e9cb3182c4aa05895889 answers_sha256=eb182753f51747f106ca8d9579fc8bc025a263373a82df70a40deae65119b73e unknown_commands=0
2026-12-03 17:27:16 UTC  DONE  all conditions hold
2026-12-03 17:28:00 UTC  DONE  all conditions hold
```
