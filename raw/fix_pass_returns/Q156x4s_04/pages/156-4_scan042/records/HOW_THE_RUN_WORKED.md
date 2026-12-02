# How the run worked: Q156x4s_04_156-4_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_04_156-4_042

Page: cote 156-4, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 16:05:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:07 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=39
2026-12-02 15:59:39 UTC  CROP  P04 P04_c01.jpg scan_box=860,356,1430,505 size=700x183
2026-12-02 15:59:39 UTC  CROP  P07 P07_c01.jpg scan_box=1395,459,1649,607 size=700x408
2026-12-02 15:59:40 UTC  CROP  P08 P08_c01.jpg scan_box=275,620,650,731 size=700x207
2026-12-02 15:59:40 UTC  CROP  P13 P13_c01.jpg scan_box=582,1030,676,1109 size=700x588
2026-12-02 15:59:41 UTC  CROP  P14 P14_c01.jpg scan_box=1217,976,1420,1076 size=700x345
2026-12-02 15:59:41 UTC  CROP  P15 P15_c01.jpg scan_box=1016,1066,1253,1158 size=700x272
2026-12-02 15:59:41 UTC  CROP  P16 P16_c01.jpg scan_box=414,1193,506,1265 size=700x548
2026-12-02 15:59:42 UTC  CROP  P17 P17_c01.jpg scan_box=923,1325,1099,1406 size=700x322
2026-12-02 15:59:42 UTC  CROP  P18 P18_c01.jpg scan_box=1095,1285,1441,1391 size=700x214
2026-12-02 15:59:43 UTC  CROP  P19 P19_c01.jpg scan_box=460,1430,654,1517 size=700x314
2026-12-02 15:59:43 UTC  CROP  P20 P20_c01.jpg scan_box=923,1389,1134,1481 size=700x305
2026-12-02 15:59:44 UTC  CROP  P21 P21_c01.jpg scan_box=288,1535,477,1613 size=700x289
2026-12-02 15:59:44 UTC  CROP  P22 P22_c01.jpg scan_box=745,1476,1014,1579 size=700x268
2026-12-02 15:59:44 UTC  CROP  P23 P23_c01.jpg scan_box=1134,1459,1326,1569 size=700x401
2026-12-02 15:59:45 UTC  CROP  P24 P24_c01.jpg scan_box=764,1568,944,1659 size=700x354
2026-12-02 15:59:45 UTC  CROP  P26 P26_c01.jpg scan_box=794,1934,965,2025 size=700x373
2026-12-02 15:59:46 UTC  CROP  P28 P28_c01.jpg scan_box=1112,1826,1541,1942 size=700x189
2026-12-02 15:59:46 UTC  CROP  P31 P31_c01.jpg scan_box=439,2100,693,2174 size=700x204
2026-12-02 15:59:47 UTC  CROP  P32 P32_c01.jpg scan_box=1112,2082,1261,2151 size=700x324
2026-12-02 15:59:47 UTC  CROP  P34 P34_c01.jpg scan_box=555,2217,739,2290 size=700x278
2026-12-02 15:59:48 UTC  CROP  P38 P38_c01.jpg scan_box=1222,2240,1467,2322 size=700x234
2026-12-02 16:01:14 UTC  CROP  X01 X01_c01.jpg scan_box=632,2103,771,2162 size=700x297 on=G05
2026-12-02 16:02:27 UTC  READINGS  places=21 letters=33 seen_sha256=21fbc9ed76bfb23bc2e05aaf4d752bce907c3e5c4322a3d27851bd2e78efc048
2026-12-02 16:05:00 UTC  APPLY  places=21 changed=9 page_sha256=fa9a23e0cdbb73ab1c34e062452635ca64124b2b25e20202067e1965a1ce4060 answers_sha256=2c063702faeb1879d5fa5b323000aa116aff75bec0d467f646dcf36b04a31e99 unknown_commands=0
2026-12-02 16:05:00 UTC  DONE  all conditions hold
```
