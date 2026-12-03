# How the run worked: Q157x2_27_157-2_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_27_157-2_135

Page: cote 157-2, scan 135. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:31 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-03 15:25:14 UTC  CROP  P01 P01_c01.jpg scan_box=661,158,849,229 size=700x264
2026-12-03 15:25:14 UTC  CROP  P02 P02_c01.jpg scan_box=1304,220,1460,295 size=700x337
2026-12-03 15:25:14 UTC  CROP  P04 P04_c01.jpg scan_box=588,644,857,729 size=700x221
2026-12-03 15:25:15 UTC  CROP  P06 P06_c01.jpg scan_box=1149,665,1282,736 size=700x374
2026-12-03 15:25:15 UTC  CROP  P07 P07_c01.jpg scan_box=411,848,520,946 size=700x629
2026-12-03 15:25:15 UTC  CROP  P07 P07_c02.jpg scan_box=1343,801,1489,887 size=700x412
2026-12-03 15:25:15 UTC  CROP  P08 P08_c01.jpg scan_box=630,933,800,1029 size=700x395
2026-12-03 15:25:16 UTC  CROP  P08 P08_c02.jpg scan_box=1080,908,1224,1042 size=700x651
2026-12-03 15:25:16 UTC  CROP  P10 P10_c01.jpg scan_box=835,1172,1147,1265 size=700x209
2026-12-03 15:25:16 UTC  CROP  P10 P10_c02.jpg scan_box=1337,1161,1662,1246 size=700x183
2026-12-03 15:25:17 UTC  CROP  P12 P12_c01.jpg scan_box=389,1514,532,1614 size=700x490
2026-12-03 15:25:17 UTC  CROP  P15 P15_c01.jpg scan_box=728,2054,830,2147 size=700x638
2026-12-03 15:25:17 UTC  CROP  P15 P15_c02.jpg scan_box=1234,1873,1455,1958 size=700x269
2026-12-03 15:25:18 UTC  CROP  P15 P15_c03.jpg scan_box=1121,2020,1456,2119 size=700x207
2026-12-03 15:25:18 UTC  CROP  P16 P16_c01.jpg scan_box=1513,2248,1606,2340 size=700x692
2026-12-03 15:26:31 UTC  READINGS  places=10 letters=10 seen_sha256=4acf7371476c02c931e7662a50d8ca45d2d69bbdd3736aa4294805edf8312275
2026-12-03 15:28:30 UTC  APPLY  places=10 changed=9 page_sha256=cd5e10d2060f9b4d5504f7f6b4775e54637ae50a3c39c3513332fe05ee423f50 answers_sha256=ec5f65d8d08de1c9f1363624d8ef2eb021d9c9f877394234bbf5aef186da5fb2 unknown_commands=0
2026-12-03 15:28:30 UTC  DONE  all conditions hold
```
