# How the run worked: Q101_03_101_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_03_101_020

Page: cote 101, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:25 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=17
2026-12-02 11:58:41 UTC  CROP  P01 P01_c01.jpg scan_box=851,31,1460,136 size=700x121
2026-12-02 11:58:41 UTC  CROP  P01 P01_c02.jpg scan_box=1306,117,1696,205 size=700x158
2026-12-02 11:58:41 UTC  CROP  P02 P02_c01.jpg scan_box=506,322,1240,425 size=700x98
2026-12-02 11:58:41 UTC  CROP  P03 P03_c01.jpg scan_box=1279,371,1726,455 size=700x132
2026-12-02 11:58:42 UTC  CROP  P04 P04_c01.jpg scan_box=291,436,773,522 size=700x125
2026-12-02 11:58:42 UTC  CROP  P04 P04_c02.jpg scan_box=744,422,1381,500 size=700x86
2026-12-02 11:58:42 UTC  CROP  P05 P05_c01.jpg scan_box=995,452,1683,540 size=700x90
2026-12-02 11:58:42 UTC  CROP  P06 P06_c01.jpg scan_box=273,565,694,647 size=700x136
2026-12-02 11:58:42 UTC  CROP  P07 P07_c01.jpg scan_box=1314,574,1700,680 size=700x192
2026-12-02 11:58:42 UTC  CROP  P07 P07_c02.jpg scan_box=423,692,840,788 size=700x161
2026-12-02 11:58:43 UTC  CROP  P08 P08_c01.jpg scan_box=470,871,1048,968 size=700x117
2026-12-02 11:58:43 UTC  CROP  P08 P08_c02.jpg scan_box=955,884,1507,1112 size=700x289
2026-12-02 11:58:43 UTC  CROP  P09 P09_c01.jpg scan_box=738,1153,1280,1229 size=700x98
2026-12-02 11:58:43 UTC  CROP  P10 P10_c01.jpg scan_box=588,1231,1137,1310 size=700x101
2026-12-02 11:58:43 UTC  CROP  P10 P10_c02.jpg scan_box=1241,1230,1715,1316 size=700x127
2026-12-02 11:58:43 UTC  CROP  P11 P11_c01.jpg scan_box=1000,1378,1271,1460 size=700x212
2026-12-02 11:58:44 UTC  CROP  P12 P12_c01.jpg scan_box=591,1704,990,1769 size=700x114
2026-12-02 11:58:44 UTC  CROP  P13 P13_c01.jpg scan_box=633,1755,1119,1827 size=700x104
2026-12-02 11:58:44 UTC  CROP  P14 P14_c01.jpg scan_box=679,1819,1282,1914 size=700x110
2026-12-02 11:58:44 UTC  CROP  P15 P15_c01.jpg scan_box=1116,1917,1624,2050 size=700x183
2026-12-02 11:58:45 UTC  CROP  P16 P16_c01.jpg scan_box=312,2039,865,2105 size=700x84
2026-12-02 11:58:45 UTC  CROP  P17 P17_c01.jpg scan_box=643,2097,1199,2183 size=700x108
2026-12-02 12:00:26 UTC  READINGS  places=18 letters=36 seen_sha256=2126d9b44dac0b76406fc3ec11facf4346d5b5fd17a5509c3f5c7948d35e6c19
2026-12-02 12:02:08 UTC  CROP  P04 P04_c03.jpg scan_box=456,450,570,509 size=700x362
2026-12-02 12:02:08 UTC  CROP  P07 P07_c03.jpg scan_box=690,626,812,675 size=700x281
2026-12-02 12:02:08 UTC  CROP  P19 P19_c01.jpg scan_box=32,1653,204,1785 size=700x537 on=G05
2026-12-02 12:05:40 UTC  APPLY  places=18 changed=9 page_sha256=583272d8ca519d6bfe96d2497a9809f1048b00e9e083cac07a2130e872cf3ec3 answers_sha256=0e6888d1d94c17696db3f93d7c8972776bb629df87fa2c381cf9ae66df573d9c unknown_commands=0
2026-12-02 12:05:40 UTC  DONE  all conditions hold
2026-12-02 12:14:23 UTC  DONE  all conditions hold
```
