# How the run worked: P70_05_70_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_05_70_084

Page: cote 70, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-02 08:05:21 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=17
2026-12-02 08:06:33 UTC  CROP  P01 P01_c01.jpg scan_box=472,50,784,122 size=700x162
2026-12-02 08:06:33 UTC  CROP  P02 P02_c01.jpg scan_box=582,150,982,232 size=700x144
2026-12-02 08:06:33 UTC  CROP  P05 P05_c01.jpg scan_box=236,503,572,586 size=700x173
2026-12-02 08:06:33 UTC  CROP  P06 P06_c01.jpg scan_box=612,581,1143,673 size=700x121
2026-12-02 08:06:33 UTC  CROP  P06 P06_c02.jpg scan_box=896,763,1365,849 size=700x128
2026-12-02 08:06:33 UTC  CROP  P07 P07_c01.jpg scan_box=657,977,1034,1179 size=700x375
2026-12-02 08:06:34 UTC  CROP  P07 P07_c02.jpg scan_box=1018,1052,1359,1166 size=700x234
2026-12-02 08:06:34 UTC  CROP  P08 P08_c01.jpg scan_box=860,1298,1197,1441 size=700x297
2026-12-02 08:06:34 UTC  CROP  P09 P09_c01.jpg scan_box=389,1574,785,1656 size=700x145
2026-12-02 08:06:34 UTC  CROP  P11 P11_c01.jpg scan_box=937,1645,1092,1721 size=700x343
2026-12-02 08:06:34 UTC  CROP  P13 P13_c01.jpg scan_box=283,1873,394,1950 size=700x486
2026-12-02 08:06:34 UTC  CROP  P14 P14_c01.jpg scan_box=511,1886,947,2063 size=700x284
2026-12-02 08:06:35 UTC  CROP  P14 P14_c02.jpg scan_box=991,1883,1659,2013 size=700x136
2026-12-02 08:06:35 UTC  CROP  P15 P15_c01.jpg scan_box=422,2066,567,2146 size=700x386
2026-12-02 08:06:35 UTC  CROP  P16 P16_c01.jpg scan_box=1011,2062,1400,2147 size=700x153
2026-12-02 08:06:35 UTC  CROP  P17 P17_c01.jpg scan_box=662,2236,1245,2343 size=700x128
2026-12-02 08:06:35 UTC  CROP  P19 P19_c01.jpg scan_box=16,1278,305,1561 size=700x685
2026-12-02 08:06:35 UTC  CROP  P19 P19_c02.jpg scan_box=14,1489,530,1865 size=700x510
2026-12-02 08:07:36 UTC  CROP  P19 P19_c03.jpg scan_box=320,1540,504,1691 size=700x574
2026-12-02 08:08:53 UTC  READINGS  places=14 letters=26 seen_sha256=0bd48b5d906391faec5051f93e826bc08d2b050ea7b34b11bdce6a1fcb01ffec
2026-12-02 08:12:42 UTC  APPLY  places=14 changed=13 page_sha256=97764eeee396d8457863b057cc42237fbc7e434c2c9f8c48f1d4cbf4295fa240 answers_sha256=f88c5cd6a4c9dcf5946ee865ba1c664655c5a5f3e20c932cfb5f86143dda1f4b unknown_commands=0
2026-12-02 08:12:42 UTC  DONE  all conditions hold
2026-12-02 08:17:13 UTC  APPLY  places=14 changed=13 page_sha256=97764eeee396d8457863b057cc42237fbc7e434c2c9f8c48f1d4cbf4295fa240 answers_sha256=21944b69e616cf06e7985ae0b0f634f9e29d5cffd6f644db7dc4f3da9a79a844 unknown_commands=0
2026-12-02 08:17:13 UTC  DONE  all conditions hold
2026-12-02 08:30:00 UTC  DONE  all conditions hold
2026-12-02 08:31:00 UTC  DONE  all conditions hold
```
