# How the run worked: Q157x5_73_157-5_367

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_73_157-5_367

Page: cote 157-5, scan 367. Written by tools/done.py from out/progress.log, 2026-12-03 17:33:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:27:27 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=22
2026-12-03 17:28:16 UTC  CROP  P01 P01_c01.jpg scan_box=1110,101,1227,180 size=700x473
2026-12-03 17:28:17 UTC  CROP  P02 P02_c01.jpg scan_box=234,230,333,313 size=700x587
2026-12-03 17:28:17 UTC  CROP  P03 P03_c01.jpg scan_box=595,312,795,423 size=700x388
2026-12-03 17:28:17 UTC  CROP  P03 P03_c02.jpg scan_box=815,303,1230,428 size=700x211
2026-12-03 17:28:17 UTC  CROP  P04 P04_c01.jpg scan_box=572,432,838,574 size=700x374
2026-12-03 17:28:17 UTC  CROP  P08 P08_c01.jpg scan_box=342,674,703,797 size=700x239
2026-12-03 17:28:18 UTC  CROP  P11 P11_c01.jpg scan_box=976,1157,1372,1288 size=700x232
2026-12-03 17:28:18 UTC  CROP  P15 P15_c01.jpg scan_box=897,1651,1001,1737 size=700x579 on=G03
2026-12-03 17:28:18 UTC  CROP  P16 P16_c01.jpg scan_box=412,1910,786,2061 size=700x283
2026-12-03 17:28:18 UTC  CROP  P20 P20_c01.jpg scan_box=1322,1923,1443,2038 size=700x665
2026-12-03 17:28:19 UTC  CROP  P21 P21_c01.jpg scan_box=253,2163,580,2260 size=700x208
2026-12-03 17:28:19 UTC  CROP  P22 P22_c01.jpg scan_box=1212,2016,1597,2154 size=700x251
2026-12-03 17:28:19 UTC  CROP  P22 P22_c02.jpg scan_box=258,2223,902,2332 size=700x118
2026-12-03 17:28:19 UTC  CROP  P24 P24_c01.jpg scan_box=7,789,183,1165 size=328x700
2026-12-03 17:30:02 UTC  READINGS  places=12 letters=12 seen_sha256=ac631c75a9b97ae1829eddd26f7449280b1c7db3df6cbb0ce16ec12c3cf8e3b9
2026-12-03 17:31:37 UTC  CROP  P24 P24_c02.jpg scan_box=168,1564,354,1756 size=678x700 on=G03
2026-12-03 17:33:06 UTC  APPLY  places=12 changed=9 page_sha256=a07a631625fd09d3f5d84acd65cbc489a747b5bf22a12ea99b4fb4ef980bbab7 answers_sha256=b9b294f5da7e765f182f723d473e03f98bc804aa9d682ea34fff05951bc693db unknown_commands=0
2026-12-03 17:33:06 UTC  DONE  all conditions hold
```
