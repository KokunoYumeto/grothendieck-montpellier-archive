# How the run worked: Q127_03_127_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_03_127_014

Page: cote 127, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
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
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:56 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=22
2026-12-02 12:12:51 UTC  CROP  P01 P01_c01.jpg scan_box=713,107,784,164 size=700x562
2026-12-02 12:12:52 UTC  CROP  P02 P02_c01.jpg scan_box=249,195,477,264 size=700x212
2026-12-02 12:12:53 UTC  CROP  P03 P03_c01.jpg scan_box=515,287,622,381 size=700x615
2026-12-02 12:12:53 UTC  CROP  P05 P05_c01.jpg scan_box=1453,281,1546,379 size=664x700
2026-12-02 12:12:53 UTC  CROP  P05 P05_c02.jpg scan_box=1114,287,1416,373 size=700x199
2026-12-02 12:12:54 UTC  CROP  P06 P06_c01.jpg scan_box=245,420,506,478 size=700x156
2026-12-02 12:12:54 UTC  CROP  P08 P08_c01.jpg scan_box=568,476,781,594 size=700x388
2026-12-02 12:12:54 UTC  CROP  P09 P09_c01.jpg scan_box=411,604,744,689 size=700x179
2026-12-02 12:12:55 UTC  CROP  P10 P10_c01.jpg scan_box=1409,562,1580,658 size=700x393
2026-12-02 12:12:55 UTC  CROP  P11 P11_c01.jpg scan_box=871,695,921,767 size=486x700
2026-12-02 12:12:55 UTC  CROP  P12 P12_c01.jpg scan_box=1304,677,1558,757 size=700x220
2026-12-02 12:12:55 UTC  CROP  P13 P13_c01.jpg scan_box=1114,794,1550,867 size=700x117
2026-12-02 12:12:56 UTC  CROP  P14 P14_c01.jpg scan_box=1012,1022,1179,1089 size=700x281
2026-12-02 12:12:56 UTC  CROP  P15 P15_c01.jpg scan_box=860,1141,1052,1212 size=700x259
2026-12-02 12:12:56 UTC  CROP  P16 P16_c01.jpg scan_box=1220,1104,1448,1179 size=700x230
2026-12-02 12:12:57 UTC  CROP  P17 P17_c01.jpg scan_box=666,1251,811,1343 size=700x444
2026-12-02 12:12:57 UTC  CROP  P18 P18_c01.jpg scan_box=1018,1227,1204,1307 size=700x301
2026-12-02 12:12:57 UTC  CROP  P19 P19_c01.jpg scan_box=544,1545,770,1641 size=700x297
2026-12-02 12:12:57 UTC  CROP  P19 P19_c02.jpg scan_box=984,1522,1162,1619 size=700x381
2026-12-02 12:12:57 UTC  CROP  P19 P19_c03.jpg scan_box=1185,1523,1352,1616 size=700x390
2026-12-02 12:12:58 UTC  CROP  P20 P20_c01.jpg scan_box=869,1645,981,1714 size=700x431
2026-12-02 12:12:58 UTC  CROP  P21 P21_c01.jpg scan_box=253,1773,531,1860 size=700x219
2026-12-02 12:12:58 UTC  CROP  P24 P24_c01.jpg scan_box=22,1524,251,1750 size=700x691
2026-12-02 12:12:58 UTC  CROP  P25 P25_c01.jpg scan_box=19,453,221,587 size=700x464
2026-12-02 12:14:31 UTC  CROP  P20 P20_c02.jpg scan_box=801,1651,936,1725 size=700x384
2026-12-02 12:15:14 UTC  READINGS  places=21 letters=40 seen_sha256=200e1b294bb4d8b60ebded0c9351543b1c317d659fc79768a1a7c3cf05b84d3f
2026-12-02 12:17:15 UTC  CROP  P02 P02_c02.jpg scan_box=385,194,473,266 size=700x573
2026-12-02 12:17:15 UTC  CROP  P18 P18_c02.jpg scan_box=1120,1228,1201,1302 size=700x640
2026-12-02 12:19:38 UTC  APPLY  places=21 changed=11 page_sha256=3e7875ec42a6d8edb20e11861cebd711d1c14b3b5886dc040f70938d943601a1 answers_sha256=6656a3cd958e087abd981c959440d9a9983fc08ef6a58c9aa38809be8c3e15d5 unknown_commands=0
2026-12-02 12:19:39 UTC  DONE  all conditions hold
2026-12-02 12:41:42 UTC  APPLY  places=21 changed=12 page_sha256=bacba266592d48b371a1d6c33c0f9e27e23f7d41ed86c28872e23c96106db6fc answers_sha256=5ba37a0d6c04c32ab73c60a75f0748ee129960a5db6a654ec22c782806a11a97 unknown_commands=0
2026-12-02 12:41:42 UTC  DONE  all conditions hold
2026-12-02 12:48:06 UTC  DONE  all conditions hold
```
