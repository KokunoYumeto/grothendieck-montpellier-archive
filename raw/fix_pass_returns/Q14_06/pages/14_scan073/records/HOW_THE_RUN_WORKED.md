# How the run worked: Q14_06_14_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_06_14_073

Page: cote 14, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:11 UTC.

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
| a letter | 7 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:17:25 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=14
2026-12-03 08:18:50 UTC  CROP  P01 P01_c01.jpg scan_box=204,138,338,227 size=700x465
2026-12-03 08:18:50 UTC  CROP  P03 P03_c01.jpg scan_box=589,355,843,467 size=700x309
2026-12-03 08:18:50 UTC  CROP  P03 P03_c02.jpg scan_box=1098,355,1304,455 size=700x340
2026-12-03 08:18:51 UTC  CROP  P04 P04_c01.jpg scan_box=1378,352,1670,462 size=700x264
2026-12-03 08:18:51 UTC  CROP  P09 P09_c01.jpg scan_box=374,793,459,869 size=700x626
2026-12-03 08:18:51 UTC  CROP  P10 P10_c01.jpg scan_box=193,979,340,1065 size=700x410
2026-12-03 08:18:51 UTC  CROP  P12 P12_c01.jpg scan_box=196,1279,478,1387 size=700x268
2026-12-03 08:18:51 UTC  CROP  P12 P12_c02.jpg scan_box=999,1237,1193,1380 size=700x516
2026-12-03 08:18:51 UTC  CROP  P12 P12_c03.jpg scan_box=1355,1351,1548,1467 size=700x421
2026-12-03 08:18:51 UTC  CROP  P13 P13_c01.jpg scan_box=985,1465,1047,1527 size=700x700
2026-12-03 08:18:52 UTC  CROP  P14 P14_c01.jpg scan_box=392,1585,638,1699 size=700x324
2026-12-03 08:18:52 UTC  CROP  P14 P14_c02.jpg scan_box=1015,1587,1156,1694 size=700x531
2026-12-03 08:18:52 UTC  CROP  P14 P14_c03.jpg scan_box=1418,1576,1566,1668 size=700x435
2026-12-03 08:21:16 UTC  READINGS  places=11 letters=20 seen_sha256=b005c09b9abf9a742267d305803a0f411eab652fa942b8120982ea0ce97cf01c
2026-12-03 08:22:58 UTC  CROP  P14 P14_c04.jpg scan_box=1547,1583,1667,1666 size=700x484
2026-12-03 08:22:58 UTC  CROP  P16 P16_c01.jpg scan_box=1292,310,1668,516 size=700x384 on=G01
2026-12-03 08:25:11 UTC  APPLY  places=11 changed=4 page_sha256=4dfc5bfa96bd8b7436097ebbd09aa6ef2c7933e1e2ffaf53bc6552680fd62ba2 answers_sha256=07ff7de9c3a62cbb6c7a4e7d23e0898dc3251c3b6e2f6288d90ee3ebd2ab5b11 unknown_commands=0
2026-12-03 08:25:11 UTC  DONE  all conditions hold
```
