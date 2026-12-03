# How the run worked: Q157x4_13_157-4_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_13_157-4_066

Page: cote 157-4, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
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
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P08 (none (G02 x0.84)).

## The log

```
2026-12-03 15:57:17 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-03 15:58:41 UTC  CROP  P01 P01_c01.jpg scan_box=1312,79,1675,207 size=700x247 on=page.jpg
2026-12-03 15:58:42 UTC  CROP  P02 P02_c01.jpg scan_box=507,285,824,364 size=700x174
2026-12-03 15:58:42 UTC  CROP  P03 P03_c01.jpg scan_box=332,379,793,478 size=700x150
2026-12-03 15:58:42 UTC  CROP  P04 P04_c01.jpg scan_box=372,585,613,680 size=700x276
2026-12-03 15:58:42 UTC  CROP  P07 P07_c01.jpg scan_box=1204,822,1391,920 size=700x367
2026-12-03 15:58:42 UTC  CROP  P10 P10_c01.jpg scan_box=234,1215,534,1348 size=700x310
2026-12-03 15:58:43 UTC  CROP  P10 P10_c02.jpg scan_box=550,1183,1177,1323 size=700x156
2026-12-03 15:58:43 UTC  CROP  P11 P11_c01.jpg scan_box=873,1272,974,1365 size=700x645
2026-12-03 15:58:43 UTC  CROP  P17 P17_c01.jpg scan_box=1017,1524,1306,1644 size=700x291
2026-12-03 15:58:43 UTC  CROP  P20 P20_c01.jpg scan_box=303,1705,386,1801 size=605x700
2026-12-03 15:58:44 UTC  CROP  P22 P22_c01.jpg scan_box=1187,1602,1592,1719 size=700x202
2026-12-03 15:58:44 UTC  CROP  P23 P23_c01.jpg scan_box=1421,1908,1643,1993 size=700x268
2026-12-03 15:58:44 UTC  CROP  P25 P25_c01.jpg scan_box=239,2240,743,2346 size=700x147 on=G05
2026-12-03 15:58:44 UTC  CROP  P25 P25_c02.jpg scan_box=728,2264,1161,2344 size=700x129 on=G05
2026-12-03 16:01:41 UTC  CROP  P25 P25_c03.jpg scan_box=1334,2175,1665,2293 size=700x250 on=G05
2026-12-03 16:02:25 UTC  READINGS  places=13 letters=13 seen_sha256=461822375d33747ab91d117380143bf9212dd619a77b510d00a8c045d9dbe5f7
2026-12-03 16:06:51 UTC  CROP  X01 X01_c01.jpg scan_box=391,2218,701,2322 size=700x235 on=G05
2026-12-03 16:09:39 UTC  APPLY  places=13 changed=11 page_sha256=064a25d867dcd72ce8f884270d423018f61c8a81900b9aac6393b8314593bdf7 answers_sha256=1661e859e0bcdf438cf258ba317a4f66b24d9f743686f1c2c1f32fd4d15ece95 unknown_commands=0
2026-12-03 16:09:40 UTC  DONE  all conditions hold
2026-12-03 16:12:25 UTC  DONE  all conditions hold
```
