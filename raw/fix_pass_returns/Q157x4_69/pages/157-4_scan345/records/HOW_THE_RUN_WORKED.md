# How the run worked: Q157x4_69_157-4_345

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_69_157-4_345

Page: cote 157-4, scan 345. Written by tools/done.py from out/progress.log, 2026-12-03 17:05:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:59:25 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=29
2026-12-03 17:01:08 UTC  CROP  P01 P01_c01.jpg scan_box=389,116,496,201 size=700x556
2026-12-03 17:01:08 UTC  CROP  P03 P03_c01.jpg scan_box=644,194,795,259 size=700x301
2026-12-03 17:01:08 UTC  CROP  P05 P05_c01.jpg scan_box=1207,351,1338,441 size=700x481
2026-12-03 17:01:09 UTC  CROP  P11 P11_c01.jpg scan_box=875,985,1316,1134 size=700x237
2026-12-03 17:01:09 UTC  CROP  P12 P12_c01.jpg scan_box=1391,967,1527,1051 size=700x432
2026-12-03 17:01:09 UTC  CROP  P13 P13_c01.jpg scan_box=1258,1079,1626,1160 size=700x154
2026-12-03 17:01:10 UTC  CROP  P15 P15_c01.jpg scan_box=1140,1178,1259,1288 size=700x647
2026-12-03 17:01:10 UTC  CROP  P18 P18_c01.jpg scan_box=240,1583,393,1713 size=700x595
2026-12-03 17:01:11 UTC  CROP  P21 P21_c01.jpg scan_box=546,1908,814,2013 size=700x274 on=G04
2026-12-03 17:01:11 UTC  CROP  P24 P24_c01.jpg scan_box=314,2192,405,2242 size=700x385
2026-12-03 17:01:11 UTC  CROP  P26 P26_c01.jpg scan_box=1240,2031,1598,2161 size=700x254
2026-12-03 17:01:12 UTC  CROP  P27 P27_c01.jpg scan_box=510,2201,698,2296 size=700x354
2026-12-03 17:01:12 UTC  CROP  P28 P28_c01.jpg scan_box=719,2176,873,2266 size=700x409
2026-12-03 17:02:09 UTC  CROP  X01 X01_c01.jpg scan_box=998,337,1122,437 size=700x565 on=G01
2026-12-03 17:02:09 UTC  CROP  X02 X02_c01.jpg scan_box=729,1576,901,1687 size=700x452 on=G03
2026-12-03 17:02:38 UTC  READINGS  places=13 letters=13 seen_sha256=eba3c5b38346475e05eb7f216c04110aafa0dee22bd8b14ddb1a2b42bdb68d57
2026-12-03 17:04:51 UTC  CROP-REFUSED  X01 used=15 cap=15
2026-12-03 17:05:33 UTC  APPLY  places=13 changed=12 page_sha256=2687c541ea73cd30f6152d3d2d12f6d2d2b2a94dbd8735aa4e090db7ec617659 answers_sha256=b526f68b0ba2cdc2b7be7771b3319b18087115bf548a1e303735c9f1a2b2bc57 unknown_commands=0
2026-12-03 17:05:33 UTC  DONE  all conditions hold
```
