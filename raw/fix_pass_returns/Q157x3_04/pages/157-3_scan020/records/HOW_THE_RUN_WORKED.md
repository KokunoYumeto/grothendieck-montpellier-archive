# How the run worked: Q157x3_04_157-3_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_04_157-3_020

Page: cote 157-3, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:40 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-03 15:48:19 UTC  CROP  P01 P01_c01.jpg scan_box=234,152,684,220 size=700x106
2026-12-03 15:48:19 UTC  CROP  P04 P04_c01.jpg scan_box=553,477,1168,599 size=700x139
2026-12-03 15:48:19 UTC  CROP  P04 P04_c02.jpg scan_box=1230,452,1675,577 size=700x197
2026-12-03 15:48:19 UTC  CROP  P05 P05_c01.jpg scan_box=665,617,790,704 size=700x487
2026-12-03 15:48:20 UTC  CROP  P08 P08_c01.jpg scan_box=503,572,718,638 size=700x215
2026-12-03 15:48:20 UTC  CROP  P09 P09_c01.jpg scan_box=1056,850,1310,969 size=700x328
2026-12-03 15:48:20 UTC  CROP  P10 P10_c01.jpg scan_box=729,958,1209,1074 size=700x169
2026-12-03 15:48:20 UTC  CROP  P11 P11_c01.jpg scan_box=1235,1066,1346,1150 size=700x530
2026-12-03 15:48:21 UTC  CROP  P12 P12_c01.jpg scan_box=709,1184,1064,1296 size=700x221 on=G03
2026-12-03 15:48:21 UTC  CROP  P14 P14_c01.jpg scan_box=283,1486,575,1582 size=700x230
2026-12-03 15:48:21 UTC  CROP  P16 P16_c01.jpg scan_box=722,1999,955,2089 size=700x270
2026-12-03 15:48:21 UTC  CROP  P17 P17_c01.jpg scan_box=1469,2032,1631,2118 size=700x372
2026-12-03 15:48:22 UTC  CROP  P18 P18_c01.jpg scan_box=576,2282,865,2347 size=700x157
2026-12-03 15:49:37 UTC  CROP  P09 P09_c02.jpg scan_box=1153,854,1312,949 size=700x418
2026-12-03 15:49:38 UTC  CROP  P14 P14_c02.jpg scan_box=498,1494,574,1555 size=700x562
2026-12-03 15:50:10 UTC  READINGS  places=12 letters=12 seen_sha256=017fe2948d8b695061e0b1868c5357bb12a90c5d4dd88334e775dca09f365ad5
2026-12-03 15:50:42 UTC  CROP  P08 P08_c02.jpg scan_box=1443,619,1569,728 size=700x606
2026-12-03 15:52:31 UTC  APPLY  places=12 changed=9 page_sha256=2db84e8b6e3defefbcbef71356728fed0295dacfcd54dc69a9546f8d8f75411a answers_sha256=4b00579e4922be640d75595322c9ba8e98f3448f175ec3affce909a69e3284a6 unknown_commands=0
2026-12-03 15:52:31 UTC  DONE  all conditions hold
```
