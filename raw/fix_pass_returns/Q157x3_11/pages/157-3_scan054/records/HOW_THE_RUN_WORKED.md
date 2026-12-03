# How the run worked: Q157x3_11_157-3_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_11_157-3_054

Page: cote 157-3, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 15:10:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:06:09 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-03 15:07:10 UTC  CROP  P01 P01_c01.jpg scan_box=740,368,926,444 size=700x286
2026-12-03 15:07:10 UTC  CROP  P07 P07_c01.jpg scan_box=223,768,483,840 size=700x194
2026-12-03 15:07:11 UTC  CROP  P10 P10_c01.jpg scan_box=692,1298,879,1397 size=700x371
2026-12-03 15:07:11 UTC  CROP  P12 P12_c01.jpg scan_box=580,1459,811,1535 size=700x230
2026-12-03 15:07:11 UTC  CROP  P13 P13_c01.jpg scan_box=817,1439,988,1529 size=700x368
2026-12-03 15:07:11 UTC  CROP  P14 P14_c01.jpg scan_box=740,1484,1002,1575 size=700x243
2026-12-03 15:07:11 UTC  CROP  P15 P15_c01.jpg scan_box=271,1592,583,1698 size=700x238
2026-12-03 15:07:12 UTC  CROP  P16 P16_c01.jpg scan_box=420,1639,563,1733 size=700x460
2026-12-03 15:07:12 UTC  CROP  P16 P16_c02.jpg scan_box=649,1628,1066,1720 size=700x154
2026-12-03 15:07:12 UTC  CROP  P17 P17_c01.jpg scan_box=1143,1903,1338,1949 size=700x165
2026-12-03 15:07:12 UTC  CROP  P20 P20_c01.jpg scan_box=1310,2261,1512,2326 size=700x225
2026-12-03 15:07:12 UTC  CROP  P23 P23_c01.jpg scan_box=11,2037,376,2357 size=700x614 on=page.jpg
2026-12-03 15:08:17 UTC  CROP  P20 P20_c02.jpg scan_box=1133,2258,1502,2332 size=700x140
2026-12-03 15:08:46 UTC  READINGS  places=11 letters=11 seen_sha256=260e6b9485498685c5cfc2d6bbbd4f48fa380ef30acfb6593ad6317a0bedd70b
2026-12-03 15:09:39 UTC  CROP  X01 X01_c01.jpg scan_box=272,1685,373,1755 size=700x485 on=G02
2026-12-03 15:09:39 UTC  CROP  X02 X02_c01.jpg scan_box=1473,1244,1663,1341 size=700x357 on=G02
2026-12-03 15:10:52 UTC  APPLY  places=11 changed=10 page_sha256=8cb4731d133b680217b72cb88a80384d5a5f3447fcdf07c3aef93e39cdd0a214 answers_sha256=bc938df4a89246758d65c72e4e3fd0a179260b32aedb27568bc9c97d8690a1c3 unknown_commands=0
2026-12-03 15:10:52 UTC  DONE  all conditions hold
```
