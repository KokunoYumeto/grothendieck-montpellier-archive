# How the run worked: Q157x2_67_157-2_334

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_67_157-2_334

Page: cote 157-2, scan 334. Written by tools/done.py from out/progress.log, 2026-12-03 17:16:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:10:04 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=16
2026-12-03 17:10:29 UTC  CROP  P05 P05_c01.jpg scan_box=575,618,907,727 size=700x230
2026-12-03 17:10:30 UTC  CROP  P05 P05_c02.jpg scan_box=960,581,1366,697 size=700x200
2026-12-03 17:10:30 UTC  CROP  P11 P11_c01.jpg scan_box=666,1615,914,1738 size=700x347
2026-12-03 17:10:31 UTC  CROP  P13 P13_c01.jpg scan_box=731,1821,1053,1942 size=700x263
2026-12-03 17:10:31 UTC  CROP  P15 P15_c01.jpg scan_box=799,2016,1045,2146 size=700x370
2026-12-03 17:10:32 UTC  CROP  P16 P16_c01.jpg scan_box=697,2102,1588,2255 size=700x120
2026-12-03 17:10:32 UTC  CROP  P16 P16_c02.jpg scan_box=33,2232,1649,2341 size=700x47
2026-12-03 17:10:33 UTC  CROP  P17 P17_c01.jpg scan_box=26,1915,395,2228 size=700x594 on=G04
2026-12-03 17:11:56 UTC  CROP  P16 P16_c03.jpg scan_box=1225,2068,1594,2177 size=700x207
2026-12-03 17:11:56 UTC  CROP  X01 X01_c01.jpg scan_box=987,217,1192,311 size=700x321 on=G01
2026-12-03 17:12:20 UTC  READINGS  places=6 letters=6 seen_sha256=5b4af9c3c56a8b37622fc316727a752f7f3f81bba9c3d1e5453b6b153327a11d
2026-12-03 17:16:11 UTC  APPLY  places=6 changed=6 page_sha256=0edcd521962a836a8464af69328873b283001c0e47fe3b1cc160485bac4f7151 answers_sha256=017945c004dc6382bf5965c56ca654128859d23bb2c606fd29087fc9d0b2d927 unknown_commands=0
2026-12-03 17:16:11 UTC  DONE  all conditions hold
```
