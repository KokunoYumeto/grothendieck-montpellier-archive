# How the run worked: Q12s_08_12_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_08_12_118

Page: cote 12, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 5 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:17 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=20
2026-12-02 15:53:51 UTC  CROP  X01 X01_c01.jpg scan_box=468,32,1085,220 size=700x213 on=page.jpg
2026-12-02 15:53:52 UTC  CROP  P02 P02_c01.jpg scan_box=676,283,811,387 size=700x539
2026-12-02 15:53:52 UTC  CROP  P04 P04_c01.jpg scan_box=953,419,1126,548 size=700x522
2026-12-02 15:53:52 UTC  CROP  P05 P05_c01.jpg scan_box=183,597,441,738 size=700x383
2026-12-02 15:53:52 UTC  CROP  P06 P06_c01.jpg scan_box=330,641,442,720 size=700x494
2026-12-02 15:53:52 UTC  CROP  P07 P07_c01.jpg scan_box=981,597,1191,677 size=700x267 on=G01
2026-12-02 15:53:52 UTC  CROP  P10 P10_c01.jpg scan_box=956,1413,1391,1530 size=700x188
2026-12-02 15:53:52 UTC  CROP  P12 P12_c01.jpg scan_box=718,1550,997,1653 size=700x258
2026-12-02 15:53:53 UTC  CROP  P14 P14_c01.jpg scan_box=732,1692,923,1783 size=700x334
2026-12-02 15:53:53 UTC  CROP  P16 P16_c01.jpg scan_box=1160,1770,1583,1899 size=700x213
2026-12-02 15:53:53 UTC  CROP  P17 P17_c01.jpg scan_box=681,1852,796,1920 size=700x414
2026-12-02 15:53:53 UTC  CROP  P18 P18_c01.jpg scan_box=851,1891,986,1975 size=700x436
2026-12-02 15:53:53 UTC  CROP  P19 P19_c01.jpg scan_box=820,1987,911,2066 size=700x608
2026-12-02 15:53:53 UTC  CROP  P20 P20_c01.jpg scan_box=975,2119,1466,2218 size=700x141
2026-12-02 15:53:53 UTC  CROP  P21 P21_c01.jpg scan_box=132,64,468,192 size=700x267 on=page.jpg
2026-12-02 15:53:54 UTC  CROP  P22 P22_c01.jpg scan_box=188,744,456,835 size=700x238 on=G01
2026-12-02 15:53:54 UTC  CROP  P23 P23_c01.jpg scan_box=168,816,468,980 size=700x383 on=page.jpg
2026-12-02 15:54:38 UTC  CROP  P16 P16_c02.jpg scan_box=1352,1781,1458,1846 size=700x429
2026-12-02 15:54:38 UTC  CROP  X02 X02_c01.jpg scan_box=735,1787,1041,1865 size=700x178 on=G03
2026-12-02 15:55:22 UTC  READINGS  places=18 letters=21 seen_sha256=79f3539682678c65b4faa92754373c4e47242d72db5c8048c0f2a9dc0cd98c98
2026-12-02 15:56:08 UTC  CROP  P14 P14_c02.jpg scan_box=888,1679,1045,1761 size=700x366
2026-12-02 15:56:08 UTC  CROP  P14 P14_c03.jpg scan_box=1151,1685,1483,1790 size=700x221
2026-12-02 15:56:08 UTC  CROP  P12 P12_c02.jpg scan_box=1125,1555,1341,1669 size=700x369
2026-12-02 15:56:08 UTC  CROP  P25 P25_c01.jpg scan_box=36,1451,231,1561 size=700x395 on=G03
2026-12-02 15:56:09 UTC  CROP  P20 P20_c02.jpg scan_box=1312,2126,1418,2212 size=700x568
2026-12-02 15:58:23 UTC  APPLY  places=18 changed=6 page_sha256=2555bd04acb2822463e2aca4e074a55e07a70cda1a2c3cfd85e41cb19d89c853 answers_sha256=a751d884c0ac154d9337cd0aed3a085be0151c8a216c54a2a3b06ad6211bb787 unknown_commands=0
2026-12-02 15:58:24 UTC  DONE  all conditions hold
```
