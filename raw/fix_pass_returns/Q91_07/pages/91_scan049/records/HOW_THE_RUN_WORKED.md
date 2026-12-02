# How the run worked: Q91_07_91_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_07_91_049

Page: cote 91, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 09:58:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:28:58 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=22
2026-12-02 09:30:28 UTC  CROP  P01 P01_c01.jpg scan_box=473,77,576,160 size=700x564
2026-12-02 09:30:28 UTC  CROP  P03 P03_c01.jpg scan_box=948,74,1238,155 size=700x196
2026-12-02 09:30:29 UTC  CROP  P06 P06_c01.jpg scan_box=370,271,520,342 size=700x331
2026-12-02 09:30:29 UTC  CROP  P08 P08_c01.jpg scan_box=1407,607,1546,715 size=700x544
2026-12-02 09:30:29 UTC  CROP  P10 P10_c01.jpg scan_box=1550,744,1637,811 size=700x539
2026-12-02 09:30:29 UTC  CROP  P11 P11_c01.jpg scan_box=876,829,990,905 size=700x467
2026-12-02 09:30:29 UTC  CROP  P12 P12_c01.jpg scan_box=817,916,1012,1033 size=700x420
2026-12-02 09:30:29 UTC  CROP  P13 P13_c01.jpg scan_box=679,1084,899,1193 size=700x347
2026-12-02 09:30:30 UTC  CROP  P16 P16_c01.jpg scan_box=948,1396,1040,1483 size=700x662
2026-12-02 09:30:30 UTC  CROP  P17 P17_c01.jpg scan_box=981,1473,1229,1587 size=700x322
2026-12-02 09:30:30 UTC  CROP  P18 P18_c01.jpg scan_box=772,1584,1162,1664 size=700x144
2026-12-02 09:30:30 UTC  CROP  P21 P21_c01.jpg scan_box=552,1869,695,2002 size=700x651
2026-12-02 09:30:30 UTC  CROP  P22 P22_c01.jpg scan_box=1354,1970,1440,2064 size=640x700
2026-12-02 09:30:30 UTC  CROP  P23 P23_c01.jpg scan_box=95,1525,363,1892 size=511x700
2026-12-02 09:30:30 UTC  CROP  X01 X01_c01.jpg scan_box=1211,1283,1472,1392 size=700x292 on=G02
2026-12-02 09:31:45 UTC  READINGS  places=15 letters=29 seen_sha256=4331fe40b212c117e33a62b6e5fd20f70f9d59c42002e50a492f64a37bd33291
2026-12-02 09:32:59 UTC  CROP  P08 P08_c02.jpg scan_box=1182,613,1422,708 size=700x277
2026-12-02 09:32:59 UTC  CROP  P12 P12_c02.jpg scan_box=609,913,834,1025 size=700x348
2026-12-02 09:32:59 UTC  CROP  X02 X02_c01.jpg scan_box=387,627,473,691 size=700x521 on=G01
2026-12-02 09:34:55 UTC  APPLY  places=15 changed=12 page_sha256=7a40fca88313f429fab816d89b102b72a2ee76268e330e3b72af398c29000db0 answers_sha256=73857e5b8cad2ce84f27037403eda27a8314cb87b778eb96b235925c521b1627 unknown_commands=0
2026-12-02 09:34:55 UTC  DONE  all conditions hold
2026-12-02 09:58:01 UTC  DONE  all conditions hold
```
