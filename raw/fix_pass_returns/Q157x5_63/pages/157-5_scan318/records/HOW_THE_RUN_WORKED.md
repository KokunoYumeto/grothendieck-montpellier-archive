# How the run worked: Q157x5_63_157-5_318

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_63_157-5_318

Page: cote 157-5, scan 318. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 5 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:21 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=37
2026-12-03 15:27:11 UTC  CROP  P02 P02_c01.jpg scan_box=843,90,1130,168 size=700x190
2026-12-03 15:27:11 UTC  CROP  P06 P06_c01.jpg scan_box=174,390,678,510 size=700x167
2026-12-03 15:27:12 UTC  CROP  P07 P07_c01.jpg scan_box=346,475,891,585 size=700x141
2026-12-03 15:27:12 UTC  CROP  P09 P09_c01.jpg scan_box=1429,513,1630,602 size=700x310
2026-12-03 15:27:12 UTC  CROP  P12 P12_c01.jpg scan_box=249,660,908,851 size=700x203
2026-12-03 15:27:13 UTC  CROP  P12 P12_c02.jpg scan_box=141,844,924,1014 size=700x152
2026-12-03 15:27:13 UTC  CROP  P15 P15_c01.jpg scan_box=1439,960,1638,1080 size=700x422
2026-12-03 15:27:13 UTC  CROP  P16 P16_c01.jpg scan_box=727,1107,1109,1230 size=700x225
2026-12-03 15:27:14 UTC  CROP  P17 P17_c01.jpg scan_box=1222,1063,1514,1212 size=700x357
2026-12-03 15:27:14 UTC  CROP  P21 P21_c01.jpg scan_box=1258,1364,1615,1519 size=700x304
2026-12-03 15:27:14 UTC  CROP  P24 P24_c01.jpg scan_box=1428,1693,1527,1775 size=700x580
2026-12-03 15:27:14 UTC  CROP  P27 P27_c01.jpg scan_box=200,1995,379,2108 size=700x442 on=G04
2026-12-03 15:27:15 UTC  CROP  P28 P28_c01.jpg scan_box=286,1966,385,2076 size=630x700 on=G04
2026-12-03 15:27:15 UTC  CROP  P30 P30_c01.jpg scan_box=910,2062,1045,2155 size=700x482 on=G04
2026-12-03 15:27:15 UTC  CROP  P31 P31_c01.jpg scan_box=1377,1965,1650,2120 size=700x397 on=G04
2026-12-03 15:27:16 UTC  CROP  P33 P33_c01.jpg scan_box=646,2168,794,2256 size=700x416
2026-12-03 15:27:16 UTC  CROP  P36 P36_c01.jpg scan_box=663,2289,817,2361 size=700x327
2026-12-03 15:27:16 UTC  CROP  X01 X01_c01.jpg scan_box=878,272,1196,352 size=700x176 on=G01
2026-12-03 15:29:27 UTC  READINGS  places=16 letters=16 seen_sha256=23bc150ea16f452e862f99d761d87e7e9d00d605c3a27ef323161d89a6f625b5
2026-12-03 15:32:44 UTC  APPLY  places=16 changed=16 page_sha256=502f3f0933e538b613778eec6fa98aea1f9e398ab0276023faddf263df644f12 answers_sha256=ba60be7b5c1568c48fcf1c1213d6bcdc9bec4959a1cedaf951e438afd950ccb2 unknown_commands=0
2026-12-03 15:32:44 UTC  DONE  all conditions hold
```
