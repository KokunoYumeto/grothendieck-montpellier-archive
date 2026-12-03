# How the run worked: Q157x2_60_157-2_302

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_60_157-2_302

Page: cote 157-2, scan 302. Written by tools/done.py from out/progress.log, 2026-12-03 16:11:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:27 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-03 16:04:31 UTC  CROP  P01 P01_c01.jpg scan_box=562,113,943,278 size=700x303
2026-12-03 16:04:31 UTC  CROP  P01 P01_c02.jpg scan_box=1188,104,1562,217 size=700x211
2026-12-03 16:04:32 UTC  CROP  P05 P05_c01.jpg scan_box=292,665,400,747 size=700x531
2026-12-03 16:04:32 UTC  CROP  P06 P06_c01.jpg scan_box=643,706,1024,876 size=700x312
2026-12-03 16:04:32 UTC  CROP  P06 P06_c02.jpg scan_box=1016,683,1225,826 size=700x479
2026-12-03 16:04:32 UTC  CROP  P07 P07_c01.jpg scan_box=433,1216,794,1451 size=700x456
2026-12-03 16:04:33 UTC  CROP  P07 P07_c02.jpg scan_box=708,1171,1149,1268 size=700x154
2026-12-03 16:04:33 UTC  CROP  P11 P11_c01.jpg scan_box=755,1890,955,2015 size=700x438
2026-12-03 16:04:33 UTC  CROP  P12 P12_c01.jpg scan_box=1256,1843,1524,1992 size=700x389
2026-12-03 16:04:33 UTC  CROP  P13 P13_c01.jpg scan_box=1067,1961,1411,2055 size=700x191
2026-12-03 16:04:34 UTC  CROP  P14 P14_c01.jpg scan_box=834,2051,1105,2158 size=700x276
2026-12-03 16:04:34 UTC  CROP  P14 P14_c02.jpg scan_box=1087,2027,1248,2108 size=700x352
2026-12-03 16:04:34 UTC  CROP  P16 P16_c01.jpg scan_box=413,2246,522,2333 size=700x559
2026-12-03 16:06:24 UTC  READINGS  places=9 letters=9 seen_sha256=f959ba3cab9d2b14829a3f228c45395de25d0db150ed99cde74d70b44a2054b4
2026-12-03 16:08:35 UTC  CROP  P06 P06_c03.jpg scan_box=711,772,803,851 size=700x601
2026-12-03 16:08:35 UTC  CROP  X01 X01_c01.jpg scan_box=937,973,1027,1036 size=700x490 on=G03
2026-12-03 16:11:19 UTC  APPLY  places=9 changed=5 page_sha256=b604105ffe140dd9fe065c3471b5ef20b0d83a6964bb840abfaf97bc12af6aab answers_sha256=0b37ace132aa72fce6760ccd1ee7f427ad0ed3b5eb753eb182c730d564b8da35 unknown_commands=0
2026-12-03 16:11:19 UTC  DONE  all conditions hold
2026-12-03 16:11:52 UTC  DONE  all conditions hold
```
