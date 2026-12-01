# How the run worked: N34_11_34_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_11_34_133

Page: cote 34, scan 133. Written by tools/done.py from out/progress.log, 2026-12-01 18:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:41:31 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=10
2026-12-01 17:42:29 UTC  CROP  P01 P01_c01.jpg scan_box=387,15,595,86 size=700x239
2026-12-01 17:42:29 UTC  CROP  P01 P01_c02.jpg scan_box=442,70,591,260 size=549x700
2026-12-01 17:42:29 UTC  CROP  P01 P01_c03.jpg scan_box=596,15,798,153 size=700x478
2026-12-01 17:42:30 UTC  CROP  P07 P07_c01.jpg scan_box=838,998,1080,1091 size=700x269
2026-12-01 17:42:30 UTC  CROP  P08 P08_c01.jpg scan_box=1445,983,1665,1069 size=700x274
2026-12-01 17:42:30 UTC  CROP  P09 P09_c01.jpg scan_box=730,1108,829,1179 size=700x502
2026-12-01 17:42:31 UTC  CROP  P15 P15_c01.jpg scan_box=637,1542,753,1627 size=700x513
2026-12-01 17:42:31 UTC  CROP  P16 P16_c01.jpg scan_box=1190,1471,1446,1571 size=700x273
2026-12-01 17:42:32 UTC  CROP  P17 P17_c01.jpg scan_box=1567,1478,1639,1550 size=700x700
2026-12-01 17:42:32 UTC  CROP  P20 P20_c01.jpg scan_box=1280,1671,1519,1744 size=700x214
2026-12-01 17:42:33 UTC  CROP  P21 P21_c01.jpg scan_box=1180,1765,1372,1841 size=700x277
2026-12-01 17:43:06 UTC  READINGS  places=9 letters=17 seen_sha256=75aae289adb6f5f6709e2d60e454c63a0eb06165a1147cfc1c71a3592b2ba297
2026-12-01 17:43:40 UTC  CROP  P01 P01_c04.jpg scan_box=315,269,757,377 size=700x171
2026-12-01 17:44:31 UTC  APPLY  places=9 changed=3 page_sha256=8a3e5ed7c5d9bcd1134a6bb6dd6aa61294eab4d8a12abad24875b511036d7433 answers_sha256=c7d540096804e075dc7328419023e4f363753fb88e6aa91e2093ede19eb31236 unknown_commands=0
2026-12-01 17:44:31 UTC  DONE  all conditions hold
2026-12-01 18:14:28 UTC  DONE  all conditions hold
```
