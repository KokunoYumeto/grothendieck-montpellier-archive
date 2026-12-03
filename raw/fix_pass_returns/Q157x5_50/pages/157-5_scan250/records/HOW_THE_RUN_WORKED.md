# How the run worked: Q157x5_50_157-5_250

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_50_157-5_250

Page: cote 157-5, scan 250. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:15:59 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=18
2026-12-03 15:17:01 UTC  CROP  P05 P05_c01.jpg scan_box=231,766,530,848 size=700x192
2026-12-03 15:17:02 UTC  CROP  P07 P07_c01.jpg scan_box=1165,744,1400,827 size=700x247
2026-12-03 15:17:02 UTC  CROP  P08 P08_c01.jpg scan_box=1437,764,1619,830 size=700x254
2026-12-03 15:17:03 UTC  CROP  P09 P09_c01.jpg scan_box=235,1114,489,1209 size=700x262
2026-12-03 15:17:03 UTC  CROP  P10 P10_c01.jpg scan_box=641,1098,792,1170 size=700x334
2026-12-03 15:17:04 UTC  CROP  P11 P11_c01.jpg scan_box=875,1148,987,1217 size=700x431
2026-12-03 15:17:05 UTC  CROP  P16 P16_c01.jpg scan_box=1036,1676,1610,1832 size=700x190
2026-12-03 15:17:05 UTC  CROP  P17 P17_c01.jpg scan_box=1550,1792,1622,1888 size=525x700
2026-12-03 15:17:06 UTC  CROP  P18 P18_c01.jpg scan_box=253,1863,823,2021 size=700x194
2026-12-03 15:17:07 UTC  CROP  P18 P18_c02.jpg scan_box=919,2188,1625,2321 size=700x132
2026-12-03 15:17:08 UTC  CROP  P20 P20_c01.jpg scan_box=14,20,230,536 size=293x700 on=G01
2026-12-03 15:17:08 UTC  CROP  P20 P20_c02.jpg scan_box=12,487,252,996 size=330x700 on=G01
2026-12-03 15:18:29 UTC  READINGS  places=10 letters=10 seen_sha256=1afebbaada083fc5184daff68a052e0784bfa9e4613ab9dc161c7932d8a7f59a
2026-12-03 15:20:12 UTC  CROP  X01 X01_c01.jpg scan_box=688,411,1295,527 size=700x134 on=G01
2026-12-03 15:21:53 UTC  APPLY  places=10 changed=7 page_sha256=117eb2e0b3deb316385316f6c26b0a4ace964a81c9317f86b9a37e6279e069e2 answers_sha256=4e5bcd65b4e549d313ea486b903994dbebbf34a0b3685ea51b3ceea740ab5196 unknown_commands=0
2026-12-03 15:21:54 UTC  DONE  all conditions hold
```
