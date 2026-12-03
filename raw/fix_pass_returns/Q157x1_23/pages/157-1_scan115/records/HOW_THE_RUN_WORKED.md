# How the run worked: Q157x1_23_157-1_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_23_157-1_115

Page: cote 157-1, scan 115. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:03 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 15:50:23 UTC  CROP  P01 P01_c01.jpg scan_box=762,95,911,172 size=700x362
2026-12-03 15:50:24 UTC  CROP  P03 P03_c01.jpg scan_box=1476,159,1595,237 size=700x459
2026-12-03 15:50:24 UTC  CROP  P04 P04_c01.jpg scan_box=673,293,889,392 size=700x321
2026-12-03 15:50:24 UTC  CROP  P10 P10_c01.jpg scan_box=852,653,1169,742 size=700x197
2026-12-03 15:50:24 UTC  CROP  P11 P11_c01.jpg scan_box=823,736,1047,831 size=700x297
2026-12-03 15:50:25 UTC  CROP  P12 P12_c01.jpg scan_box=650,1240,990,1320 size=700x165
2026-12-03 15:50:25 UTC  CROP  P13 P13_c01.jpg scan_box=488,1287,974,1380 size=700x134
2026-12-03 15:50:25 UTC  CROP  P14 P14_c01.jpg scan_box=706,1380,1171,1481 size=700x152
2026-12-03 15:50:26 UTC  CROP  P15 P15_c01.jpg scan_box=661,1475,919,1590 size=700x312
2026-12-03 15:50:27 UTC  CROP  P17 P17_c01.jpg scan_box=1456,1999,1666,2098 size=700x330
2026-12-03 15:50:27 UTC  CROP  P17 P17_c02.jpg scan_box=276,2124,572,2235 size=700x262
2026-12-03 15:50:27 UTC  CROP  P18 P18_c01.jpg scan_box=327,2262,447,2348 size=700x502
2026-12-03 15:50:28 UTC  CROP  X01 X01_c01.jpg scan_box=620,1634,968,1792 size=700x318 on=G04
2026-12-03 15:52:08 UTC  READINGS  places=11 letters=11 seen_sha256=daa0a1811d9f84c6239475a9507f0fbe83621222113f828be0393757cac817dc
2026-12-03 15:54:57 UTC  APPLY  places=11 changed=10 page_sha256=b6ed2da3cd278ea29bd3ba987e861ea9f7f9ee6af95b696d1a742842368467cf answers_sha256=d935969d58e85c7421725c028370deff7d71cf7ab4114057e29e0629904de91d unknown_commands=0
2026-12-03 15:54:57 UTC  DONE  all conditions hold
```
