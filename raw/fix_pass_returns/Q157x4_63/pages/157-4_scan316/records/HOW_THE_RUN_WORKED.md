# How the run worked: Q157x4_63_157-4_316

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_63_157-4_316

Page: cote 157-4, scan 316. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:03 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=9
2026-12-03 15:54:45 UTC  CROP  P02 P02_c01.jpg scan_box=838,552,1295,669 size=700x179
2026-12-03 15:54:45 UTC  CROP  P07 P07_c01.jpg scan_box=637,1639,1204,1787 size=700x183
2026-12-03 15:54:46 UTC  CROP  P07 P07_c02.jpg scan_box=627,1762,1124,1946 size=700x259
2026-12-03 15:54:46 UTC  CROP  P07 P07_c03.jpg scan_box=1056,1739,1653,1917 size=700x209
2026-12-03 15:54:46 UTC  CROP  P07 P07_c04.jpg scan_box=123,1769,308,1904 size=700x511
2026-12-03 15:54:46 UTC  CROP  P08 P08_c01.jpg scan_box=550,2134,737,2194 size=700x225
2026-12-03 15:55:28 UTC  READINGS  places=3 letters=3 seen_sha256=96f7fe61bd2812be3b839cd9ed5c8a13be301f1e8223077b1d969ed8c8482130
2026-12-03 15:56:47 UTC  CROP  X01 X01_c01.jpg scan_box=1323,967,1652,1080 size=700x240 on=G01
2026-12-03 15:56:48 UTC  CROP  X02 X02_c01.jpg scan_box=985,2023,1373,2114 size=700x164 on=G03
2026-12-03 15:57:20 UTC  APPLY  places=3 changed=2 page_sha256=26e5bf2ead2e27b694c0b6d3f1fb63e6aef7b44a2747478beff10b339df17be2 answers_sha256=79bd55452b188033295f4977ff218f8edeeec4e90c147cf16f2b4614ac8a670f unknown_commands=0
2026-12-03 15:57:21 UTC  DONE  all conditions hold
```
