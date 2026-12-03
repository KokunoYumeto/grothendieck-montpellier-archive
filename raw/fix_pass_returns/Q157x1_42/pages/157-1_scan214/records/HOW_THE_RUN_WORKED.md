# How the run worked: Q157x1_42_157-1_214

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_42_157-1_214

Page: cote 157-1, scan 214. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:32 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-03 16:01:15 UTC  CROP  P01 P01_c01.jpg scan_box=1448,155,1590,224 size=700x340
2026-12-03 16:01:15 UTC  CROP  P02 P02_c01.jpg scan_box=248,262,406,342 size=700x354
2026-12-03 16:01:15 UTC  CROP  P05 P05_c01.jpg scan_box=523,640,675,738 size=700x451
2026-12-03 16:01:15 UTC  CROP  P05 P05_c02.jpg scan_box=886,619,1290,716 size=700x168
2026-12-03 16:01:15 UTC  CROP  P07 P07_c01.jpg scan_box=576,851,863,920 size=700x168
2026-12-03 16:01:16 UTC  CROP  P09 P09_c01.jpg scan_box=527,1014,688,1132 size=700x513
2026-12-03 16:01:16 UTC  CROP  P12 P12_c01.jpg scan_box=463,1656,743,1745 size=700x222
2026-12-03 16:01:16 UTC  CROP  P13 P13_c01.jpg scan_box=200,1772,353,1868 size=700x439
2026-12-03 16:01:16 UTC  CROP  P14 P14_c01.jpg scan_box=1015,1718,1382,1832 size=700x217
2026-12-03 16:01:16 UTC  CROP  P15 P15_c01.jpg scan_box=989,1883,1111,1960 size=700x442
2026-12-03 16:01:17 UTC  CROP  P17 P17_c01.jpg scan_box=671,2182,828,2245 size=700x281
2026-12-03 16:02:58 UTC  READINGS  places=10 letters=10 seen_sha256=1b93659cd9e2d217f444e0082a72484535caedcd35571352e6b87459fb97c211
2026-12-03 16:05:38 UTC  CROP  X01 X01_c01.jpg scan_box=518,2015,614,2078 size=700x459 on=G04
2026-12-03 16:05:39 UTC  CROP  X02 X02_c01.jpg scan_box=684,2241,776,2297 size=700x426 on=G05
2026-12-03 16:06:58 UTC  APPLY  places=10 changed=8 page_sha256=bc0cd7a4acc171639a8ae218ce60dd19b0ebf850a1d50c71292fb875c32c1a54 answers_sha256=3db5981122b343437ab16768cf5d8a295cb45002cd8af9e9d2c1d37ef501cdbc unknown_commands=0
2026-12-03 16:06:58 UTC  DONE  all conditions hold
2026-12-03 16:24:21 UTC  DONE  all conditions hold
```
