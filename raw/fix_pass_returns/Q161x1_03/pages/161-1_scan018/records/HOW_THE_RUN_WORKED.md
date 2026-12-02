# How the run worked: Q161x1_03_161-1_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_03_161-1_018

Page: cote 161-1, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:26:11 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-02 08:27:04 UTC  CROP  P01 P01_c01.jpg scan_box=221,176,367,252 size=700x364
2026-12-02 08:27:05 UTC  CROP  P04 P04_c01.jpg scan_box=566,487,734,619 size=700x550
2026-12-02 08:27:05 UTC  CROP  P05 P05_c01.jpg scan_box=486,636,623,730 size=700x480
2026-12-02 08:27:05 UTC  CROP  P06 P06_c01.jpg scan_box=399,847,486,915 size=700x547 on=G03
2026-12-02 08:27:05 UTC  CROP  P06 P06_c02.jpg scan_box=718,851,850,950 size=700x525 on=G03
2026-12-02 08:27:05 UTC  CROP  P07 P07_c01.jpg scan_box=566,998,686,1103 size=700x612
2026-12-02 08:27:05 UTC  CROP  P07 P07_c02.jpg scan_box=866,998,1090,1099 size=700x316
2026-12-02 08:27:06 UTC  CROP  P10 P10_c01.jpg scan_box=1415,1331,1562,1411 size=700x381
2026-12-02 08:27:06 UTC  CROP  P11 P11_c01.jpg scan_box=1437,1373,1558,1429 size=700x324
2026-12-02 08:27:06 UTC  CROP  P12 P12_c01.jpg scan_box=228,1420,600,1467 size=700x88
2026-12-02 08:27:06 UTC  CROP  P13 P13_c01.jpg scan_box=1450,1435,1626,1494 size=700x235
2026-12-02 08:27:06 UTC  CROP  P14 P14_c01.jpg scan_box=1001,1641,1057,1688 size=700x588
2026-12-02 08:27:06 UTC  CROP  P16 P16_c01.jpg scan_box=777,1688,957,1762 size=700x288
2026-12-02 08:27:06 UTC  CROP  P17 P17_c01.jpg scan_box=951,1715,1003,1756 size=700x552
2026-12-02 08:27:07 UTC  CROP  P18 P18_c01.jpg scan_box=1217,1716,1330,1769 size=700x328
2026-12-02 08:27:07 UTC  CROP  P19 P19_c01.jpg scan_box=690,1780,859,1863 size=700x344
2026-12-02 08:27:54 UTC  CROP  P05 P05_c02.jpg scan_box=1143,725,1257,792 size=700x411
2026-12-02 08:27:55 UTC  CROP  P19 P19_c02.jpg scan_box=856,1777,996,1846 size=700x345
2026-12-02 08:28:20 UTC  READINGS  places=16 letters=32 seen_sha256=5ddd4222435c528b067215581ae3602bdc441743dd655f47f6a6cc7395953781
2026-12-02 08:29:27 UTC  CROP  X01 X01_c01.jpg scan_box=231,1630,424,1700 size=700x254 on=G05
2026-12-02 08:29:27 UTC  CROP  X02 X02_c01.jpg scan_box=913,1977,1025,2050 size=700x456 on=G05
2026-12-02 08:30:49 UTC  APPLY  places=16 changed=0 page_sha256=7507652ca0a1cea7fd3be10bc0d729777666de2ab614c8e01f08d802f257e87f answers_sha256=e168ee5c19762758d5a7554203a6fcc4443952238025ef9936d6cbd4d76ba27a unknown_commands=0
2026-12-02 08:30:49 UTC  DONE  all conditions hold
2026-12-02 08:49:24 UTC  DONE  all conditions hold
```
