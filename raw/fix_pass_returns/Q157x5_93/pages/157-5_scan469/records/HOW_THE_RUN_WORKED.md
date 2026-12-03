# How the run worked: Q157x5_93_157-5_469

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_93_157-5_469

Page: cote 157-5, scan 469. Written by tools/done.py from out/progress.log, 2026-12-03 17:24:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:15:28 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=22
2026-12-03 17:16:52 UTC  CROP  P03 P03_c01.jpg scan_box=972,438,1101,520 size=700x445
2026-12-03 17:16:52 UTC  CROP  P04 P04_c01.jpg scan_box=1522,410,1615,492 size=700x617
2026-12-03 17:16:53 UTC  CROP  P05 P05_c01.jpg scan_box=222,537,307,624 size=684x700
2026-12-03 17:16:53 UTC  CROP  P06 P06_c01.jpg scan_box=504,528,647,604 size=700x372 on=G01
2026-12-03 17:16:53 UTC  CROP  P07 P07_c01.jpg scan_box=663,518,740,633 size=469x700 on=G01
2026-12-03 17:16:53 UTC  CROP  P07 P07_c02.jpg scan_box=747,496,841,594 size=671x700 on=G01
2026-12-03 17:16:53 UTC  CROP  P09 P09_c01.jpg scan_box=797,887,951,1060 size=623x700
2026-12-03 17:16:54 UTC  CROP  P09 P09_c02.jpg scan_box=1175,794,1436,892 size=700x263
2026-12-03 17:16:54 UTC  CROP  P12 P12_c01.jpg scan_box=719,1229,945,1338 size=700x338
2026-12-03 17:16:54 UTC  CROP  P13 P13_c01.jpg scan_box=1492,1167,1603,1239 size=700x454
2026-12-03 17:16:54 UTC  CROP  P14 P14_c01.jpg scan_box=785,1355,881,1462 size=628x700
2026-12-03 17:16:55 UTC  CROP  P16 P16_c01.jpg scan_box=1504,1353,1663,1464 size=700x489
2026-12-03 17:16:55 UTC  CROP  P19 P19_c01.jpg scan_box=445,1730,586,1837 size=700x531 on=G03
2026-12-03 17:16:55 UTC  CROP  P21 P21_c01.jpg scan_box=912,1934,1044,2114 size=513x700
2026-12-03 17:16:55 UTC  CROP  P22 P22_c01.jpg scan_box=643,2187,782,2349 size=601x700
2026-12-03 17:16:55 UTC  CROP  P22 P22_c02.jpg scan_box=1467,2153,1605,2255 size=700x517
2026-12-03 17:18:56 UTC  CROP  P22 P22_c03.jpg scan_box=792,2162,970,2311 size=700x586
2026-12-03 17:19:26 UTC  READINGS  places=13 letters=13 seen_sha256=1d0742e132eb2f8174f620d09524bd9e7a79fd74f9d6b1e430654ef8bf601e93
2026-12-03 17:23:26 UTC  APPLY  places=13 changed=12 page_sha256=1cb9879298f4fb24e46a679782c8d29fd823d9ed2fd19cc7ca310e8f50e9f9bb answers_sha256=fcecd730a423bdcfcd3bc6464f5235f9cbc992651b0a645028e3279d7ebcc0cc unknown_commands=0
2026-12-03 17:23:26 UTC  DONE  all conditions hold
2026-12-03 17:24:05 UTC  DONE  all conditions hold
```
