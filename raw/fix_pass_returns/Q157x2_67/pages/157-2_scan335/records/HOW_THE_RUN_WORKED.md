# How the run worked: Q157x2_67_157-2_335

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_67_157-2_335

Page: cote 157-2, scan 335. Written by tools/done.py from out/progress.log, 2026-12-03 17:22:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:16:12 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=18
2026-12-03 17:17:23 UTC  CROP  P02 P02_c01.jpg scan_box=558,286,673,402 size=694x700
2026-12-03 17:17:24 UTC  CROP  P04 P04_c01.jpg scan_box=380,645,478,730 size=700x607
2026-12-03 17:17:25 UTC  CROP  P05 P05_c01.jpg scan_box=961,942,1226,1095 size=700x404
2026-12-03 17:17:25 UTC  CROP  P05 P05_c02.jpg scan_box=701,1132,857,1257 size=700x561
2026-12-03 17:17:26 UTC  CROP  P07 P07_c01.jpg scan_box=643,1334,918,1425 size=700x232 on=G03
2026-12-03 17:17:26 UTC  CROP  P10 P10_c01.jpg scan_box=828,1515,1001,1640 size=700x506
2026-12-03 17:17:27 UTC  CROP  P11 P11_c01.jpg scan_box=1219,1503,1327,1580 size=700x499
2026-12-03 17:17:27 UTC  CROP  P12 P12_c01.jpg scan_box=1182,1598,1378,1711 size=700x404
2026-12-03 17:17:28 UTC  CROP  P13 P13_c01.jpg scan_box=1395,1593,1598,1709 size=700x400
2026-12-03 17:17:28 UTC  CROP  P14 P14_c01.jpg scan_box=581,2006,745,2099 size=700x397
2026-12-03 17:17:29 UTC  CROP  P15 P15_c01.jpg scan_box=947,2156,1192,2241 size=700x243
2026-12-03 17:17:29 UTC  CROP  P17 P17_c01.jpg scan_box=403,2272,536,2327 size=700x289
2026-12-03 17:17:30 UTC  CROP  P17 P17_c02.jpg scan_box=557,2244,796,2321 size=700x226
2026-12-03 17:17:30 UTC  CROP  P18 P18_c01.jpg scan_box=1440,2224,1631,2300 size=700x279
2026-12-03 17:18:45 UTC  READINGS  places=12 letters=12 seen_sha256=9259990e4f8af0d177d9cc623bd054cbbcd8b4ae7e89882a425b4f96ec37a5bc
2026-12-03 17:22:10 UTC  APPLY  places=12 changed=9 page_sha256=adf77c65310f09a68006b3033c60f0e8c4ceca70aabe5c3cb25c3515c5e66031 answers_sha256=52a56eade77ae762a14b9e0d4dc76bd948dcd06fcd92c6e2032e482f977e00f9 unknown_commands=0
2026-12-03 17:22:11 UTC  DONE  all conditions hold
```
