# How the run worked: Q157x2_53_157-2_267

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_53_157-2_267

Page: cote 157-2, scan 267. Written by tools/done.py from out/progress.log, 2026-12-03 16:20:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X03 (none (G04 x0.91)).

## The log

```
2026-12-03 16:10:24 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=17
2026-12-03 16:11:25 UTC  CROP  P01 P01_c01.jpg scan_box=389,175,488,262 size=700x615
2026-12-03 16:11:25 UTC  CROP  P05 P05_c01.jpg scan_box=404,478,541,570 size=700x470
2026-12-03 16:11:26 UTC  CROP  P10 P10_c01.jpg scan_box=786,1008,851,1083 size=607x700
2026-12-03 16:11:27 UTC  CROP  P12 P12_c01.jpg scan_box=1351,1574,1616,1684 size=700x291
2026-12-03 16:11:27 UTC  CROP  P14 P14_c01.jpg scan_box=891,1899,977,1965 size=700x537
2026-12-03 16:11:28 UTC  CROP  P15 P15_c01.jpg scan_box=1076,1892,1218,1958 size=700x325
2026-12-03 16:11:29 UTC  CROP  P16 P16_c01.jpg scan_box=213,2193,374,2269 size=700x330
2026-12-03 16:12:37 UTC  CROP  P18 P18_c01.jpg scan_box=227,330,727,853 size=669x700 on=page.jpg
2026-12-03 16:12:38 UTC  CROP  P18 P18_c02.jpg scan_box=3,709,535,1244 size=696x700 on=page.jpg
2026-12-03 16:13:33 UTC  CROP  P18 P18_c03.jpg scan_box=24,1138,185,1279 size=700x613 on=M01
2026-12-03 16:14:40 UTC  READINGS  places=8 letters=8 seen_sha256=c9801df0edf6e74db92d2732c5df5b29e65e5568e996081335dee09a37e076ca
2026-12-03 16:17:39 UTC  CROP  X01 X01_c01.jpg scan_box=674,1310,757,1376 size=700x557 on=G03
2026-12-03 16:17:39 UTC  CROP  X02 X02_c01.jpg scan_box=436,2190,618,2253 size=700x242 on=G05
2026-12-03 16:20:33 UTC  APPLY  places=8 changed=7 page_sha256=5bc9b5f7936790947d813639689cdbf450f0e2f0c4126395d16c32dca4bf4a67 answers_sha256=d8ea63b05cee253aabeac94005043436e68767b26532de3805161a1f5ec4cb48 unknown_commands=0
2026-12-03 16:20:33 UTC  DONE  all conditions hold
2026-12-03 16:20:53 UTC  DONE  all conditions hold
```
