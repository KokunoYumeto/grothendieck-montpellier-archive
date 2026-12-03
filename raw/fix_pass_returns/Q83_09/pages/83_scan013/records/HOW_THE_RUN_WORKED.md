# How the run worked: Q83_09_83_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_09_83_013

Page: cote 83, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:48 UTC  PLACES  places=17 pictures=8 his=0 placed_by_map=34
2026-12-03 15:33:26 UTC  CROP  P01 P01_c01.jpg scan_box=1102,2148,1171,2201 size=700x538 on=G08
2026-12-03 15:33:26 UTC  CROP  P04 P04_c01.jpg scan_box=457,1987,517,2036 size=700x572 on=G08
2026-12-03 15:33:27 UTC  CROP  P05 P05_c01.jpg scan_box=1084,1927,1215,2003 size=700x406 on=G08
2026-12-03 15:33:27 UTC  CROP  P08 P08_c01.jpg scan_box=1251,1762,1326,1842 size=656x700 on=G07
2026-12-03 15:33:27 UTC  CROP  P10 P10_c01.jpg scan_box=387,1447,478,1507 size=700x462 on=G06
2026-12-03 15:33:27 UTC  CROP  P13 P13_c01.jpg scan_box=721,1189,788,1245 size=700x585 on=G04
2026-12-03 15:33:28 UTC  CROP  P14 P14_c01.jpg scan_box=948,1091,1015,1156 size=700x679 on=G04
2026-12-03 15:33:28 UTC  CROP  P16 P16_c01.jpg scan_box=1002,842,1558,1046 size=700x257 on=page.jpg
2026-12-03 15:33:28 UTC  CROP  P16 P16_c02.jpg scan_box=511,842,1035,1046 size=700x273 on=page.jpg
2026-12-03 15:33:28 UTC  CROP  P16 P16_c03.jpg scan_box=31,850,555,1046 size=700x262 on=page.jpg
2026-12-03 15:33:29 UTC  CROP  P17 P17_c01.jpg scan_box=35,799,310,852 size=700x135 on=G03
2026-12-03 15:33:29 UTC  CROP  P18 P18_c01.jpg scan_box=184,745,348,808 size=700x269 on=G03
2026-12-03 15:33:29 UTC  CROP  P20 P20_c01.jpg scan_box=7,685,109,752 size=700x460 on=G03
2026-12-03 15:33:30 UTC  CROP  P21 P21_c01.jpg scan_box=711,642,807,701 size=700x430 on=G03
2026-12-03 15:33:30 UTC  CROP  P22 P22_c01.jpg scan_box=1402,605,1455,652 size=700x621 on=G03
2026-12-03 15:33:30 UTC  CROP  P26 P26_c01.jpg scan_box=1442,440,1518,491 size=700x470 on=G02
2026-12-03 15:33:30 UTC  CROP  P28 P28_c01.jpg scan_box=1252,264,1423,319 size=700x225 on=G01
2026-12-03 15:33:31 UTC  CROP  P32 P32_c01.jpg scan_box=16,201,185,275 size=700x307 on=G01
2026-12-03 15:33:31 UTC  CROP  P34 P34_c01.jpg scan_box=799,102,889,170 size=700x529 on=G01
2026-12-03 15:35:07 UTC  READINGS  places=17 letters=17 seen_sha256=2c5b8f56b36417f71a342100ac7105fd14066871859470bdc641209f212bc1e9
2026-12-03 15:38:19 UTC  APPLY  places=17 changed=7 page_sha256=50900b0d5bec060b6ea5f41a06dfec5848abf4f8a8ed07036d7b6044e7404678 answers_sha256=6f8e789cc5f9babae6fa9b4b1b84483f8e1f9582b7e80d96642c08117fa68f0d unknown_commands=0
2026-12-03 15:38:19 UTC  DONE  all conditions hold
2026-12-03 15:56:01 UTC  DONE  all conditions hold
```
