# How the run worked: Q157x2_43_157-2_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_43_157-2_217

Page: cote 157-2, scan 217. Written by tools/done.py from out/progress.log, 2026-12-03 16:13:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:08 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=16
2026-12-03 15:58:44 UTC  CROP  P02 P02_c01.jpg scan_box=791,181,963,270 size=700x362
2026-12-03 15:58:44 UTC  CROP  P03 P03_c01.jpg scan_box=681,275,1007,358 size=700x178
2026-12-03 15:58:44 UTC  CROP  P04 P04_c01.jpg scan_box=491,464,670,576 size=700x438
2026-12-03 15:58:44 UTC  CROP  P05 P05_c01.jpg scan_box=693,463,967,565 size=700x261
2026-12-03 15:58:44 UTC  CROP  P08 P08_c01.jpg scan_box=533,959,980,1089 size=700x204
2026-12-03 15:58:45 UTC  CROP  P10 P10_c01.jpg scan_box=303,1423,476,1538 size=700x465
2026-12-03 15:58:45 UTC  CROP  P11 P11_c01.jpg scan_box=1182,1357,1262,1472 size=487x700
2026-12-03 15:58:45 UTC  CROP  P13 P13_c01.jpg scan_box=305,1526,420,1626 size=700x609
2026-12-03 15:58:45 UTC  CROP  P14 P14_c01.jpg scan_box=457,1570,884,1703 size=700x218
2026-12-03 15:58:45 UTC  CROP  P14 P14_c02.jpg scan_box=1118,1527,1575,1631 size=700x159
2026-12-03 15:58:46 UTC  CROP  P17 P17_c01.jpg scan_box=19,1009,423,1552 size=521x700 on=page.jpg
2026-12-03 15:58:46 UTC  CROP  P18 P18_c01.jpg scan_box=814,1175,1284,1384 size=700x311 on=G02
2026-12-03 15:58:46 UTC  CROP  P18 P18_c02.jpg scan_box=1273,1155,1665,1337 size=700x325 on=G02
2026-12-03 16:00:02 UTC  CROP  P04 P04_c02.jpg scan_box=375,472,528,590 size=700x540
2026-12-03 16:01:11 UTC  READINGS  places=11 letters=11 seen_sha256=166e4b4018e2d1f4f6f43b579deb0ea8aeaaff47ac6e7f87cde8762d19e154c8
2026-12-03 16:05:46 UTC  APPLY  places=11 changed=9 page_sha256=bca571a1b843710ecf1b0c046301a21bb8fb3dda48907c3f07771fdee6f44ec5 answers_sha256=ec8d3a3eea374b176aadc2f0362b95a40a0cf1ac2d2f9c9257fe6bfa0a95eec9 unknown_commands=0
2026-12-03 16:05:46 UTC  DONE  all conditions hold
2026-12-03 16:13:27 UTC  DONE  all conditions hold
```
