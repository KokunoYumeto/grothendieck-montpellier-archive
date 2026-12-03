# How the run worked: Q157x1_41_157-1_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_41_157-1_210

Page: cote 157-1, scan 210. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:18 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=21
2026-12-03 16:09:13 UTC  CROP  P01 P01_c01.jpg scan_box=1452,158,1642,238 size=700x295
2026-12-03 16:09:13 UTC  CROP  P02 P02_c01.jpg scan_box=591,237,681,306 size=700x537
2026-12-03 16:09:13 UTC  CROP  P03 P03_c01.jpg scan_box=448,423,699,544 size=700x337
2026-12-03 16:09:13 UTC  CROP  P06 P06_c01.jpg scan_box=587,585,736,681 size=700x451
2026-12-03 16:09:14 UTC  CROP  P08 P08_c01.jpg scan_box=689,625,1185,746 size=700x171
2026-12-03 16:09:14 UTC  CROP  P08 P08_c02.jpg scan_box=387,696,1377,800 size=700x74
2026-12-03 16:09:14 UTC  CROP  P09 P09_c01.jpg scan_box=255,822,390,937 size=700x596
2026-12-03 16:09:14 UTC  CROP  P13 P13_c01.jpg scan_box=1120,827,1315,954 size=700x456
2026-12-03 16:09:14 UTC  CROP  P14 P14_c01.jpg scan_box=1416,1044,1560,1121 size=700x374
2026-12-03 16:09:15 UTC  CROP  P15 P15_c01.jpg scan_box=1174,1593,1656,1715 size=700x177
2026-12-03 16:09:15 UTC  CROP  P17 P17_c01.jpg scan_box=1423,1832,1598,1910 size=700x312
2026-12-03 16:09:15 UTC  CROP  P18 P18_c01.jpg scan_box=1483,1927,1632,2010 size=700x390
2026-12-03 16:09:15 UTC  CROP  P19 P19_c01.jpg scan_box=1096,2023,1241,2122 size=700x478
2026-12-03 16:09:16 UTC  CROP  P21 P21_c01.jpg scan_box=373,2298,654,2342 size=700x110
2026-12-03 16:11:05 UTC  READINGS  places=13 letters=13 seen_sha256=faa5796c1704682f58a234bb81f9beb9d935dcd2926c3e3e15651f3ef91f22a4
2026-12-03 16:15:22 UTC  CROP  P13 P13_c02.jpg scan_box=1216,868,1306,945 size=700x599
2026-12-03 16:18:11 UTC  APPLY  places=13 changed=10 page_sha256=bdefb6df3f98deb2392073d0e22b989cde9c007c9545277ba0799a0b8e23bd84 answers_sha256=1b4f23553ba2ee4d5de36bc11027269f6f067de119672403db780881ea89fec0 unknown_commands=0
2026-12-03 16:18:11 UTC  DONE  all conditions hold
2026-12-03 16:24:00 UTC  DONE  all conditions hold
```
