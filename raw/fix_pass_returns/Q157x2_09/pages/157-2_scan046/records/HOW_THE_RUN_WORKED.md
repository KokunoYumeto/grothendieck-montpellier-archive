# How the run worked: Q157x2_09_157-2_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_09_157-2_046

Page: cote 157-2, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:05 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=16
2026-12-03 15:42:58 UTC  CROP  P01 P01_c01.jpg scan_box=320,59,575,139 size=700x220
2026-12-03 15:42:58 UTC  CROP  P02 P02_c01.jpg scan_box=371,470,516,559 size=700x430
2026-12-03 15:42:58 UTC  CROP  P03 P03_c01.jpg scan_box=662,540,852,651 size=700x409
2026-12-03 15:42:58 UTC  CROP  P03 P03_c02.jpg scan_box=1216,519,1540,617 size=700x212
2026-12-03 15:42:59 UTC  CROP  P05 P05_c01.jpg scan_box=658,1192,975,1310 size=700x261
2026-12-03 15:42:59 UTC  CROP  P05 P05_c02.jpg scan_box=1168,1156,1382,1296 size=700x458
2026-12-03 15:42:59 UTC  CROP  P06 P06_c01.jpg scan_box=546,1500,813,1601 size=700x265
2026-12-03 15:42:59 UTC  CROP  P11 P11_c01.jpg scan_box=899,1768,1303,1878 size=700x191
2026-12-03 15:43:00 UTC  CROP  P13 P13_c01.jpg scan_box=232,1893,565,1979 size=700x181
2026-12-03 15:43:00 UTC  CROP  P16 P16_c01.jpg scan_box=645,2168,835,2265 size=700x357
2026-12-03 15:43:00 UTC  CROP  P16 P16_c02.jpg scan_box=1036,2114,1249,2199 size=700x279
2026-12-03 15:44:19 UTC  READINGS  places=8 letters=8 seen_sha256=2d81ff4e6096e41c9a6d840ca99e99009efa15c86f607b4d46a5f030538ae522
2026-12-03 15:46:18 UTC  CROP  P03 P03_c03.jpg scan_box=847,541,1047,618 size=700x270
2026-12-03 15:47:17 UTC  APPLY  places=8 changed=7 page_sha256=d9a60a2ea35fa5c0d538b72c53e8cb926e89d352f5f5058e2fd0e4b871882dfb answers_sha256=3bf2b0e479a6920dce9d5fa9cbca1d1aee510a24115a2187685e5f38912f499f unknown_commands=0
2026-12-03 15:47:17 UTC  DONE  all conditions hold
2026-12-03 15:56:28 UTC  DONE  all conditions hold
```
