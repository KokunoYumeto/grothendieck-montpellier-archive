# How the run worked: Q118_01_118_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_01_118_009

Page: cote 118, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 20:03:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:30 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=17
2026-12-02 19:39:46 UTC  CROP  P01 P01_c01.jpg scan_box=233,71,374,147 size=700x377
2026-12-02 19:39:46 UTC  CROP  P02 P02_c01.jpg scan_box=374,163,942,251 size=700x108
2026-12-02 19:39:47 UTC  CROP  P02 P02_c02.jpg scan_box=391,244,961,339 size=700x117
2026-12-02 19:39:47 UTC  CROP  P03 P03_c01.jpg scan_box=388,606,1122,740 size=700x128
2026-12-02 19:39:48 UTC  CROP  P03 P03_c02.jpg scan_box=466,777,1174,865 size=700x87
2026-12-02 19:39:48 UTC  CROP  P03 P03_c03.jpg scan_box=1516,998,1794,1206 size=700x524
2026-12-02 19:39:48 UTC  CROP  P04 P04_c01.jpg scan_box=1063,1461,1517,1603 size=700x219
2026-12-02 19:39:49 UTC  CROP  P05 P05_c01.jpg scan_box=299,1884,1181,2034 size=700x119
2026-12-02 19:39:49 UTC  CROP  P05 P05_c02.jpg scan_box=400,1664,1007,1739 size=700x86
2026-12-02 19:39:50 UTC  CROP  P06 P06_c01.jpg scan_box=866,2038,1186,2135 size=700x212
2026-12-02 19:39:50 UTC  CROP  P07 P07_c01.jpg scan_box=220,2196,577,2271 size=700x147
2026-12-02 19:39:51 UTC  CROP  P08 P08_c01.jpg scan_box=155,2264,421,2400 size=700x358
2026-12-02 19:39:52 UTC  CROP  P09 P09_c01.jpg scan_box=371,2260,663,2343 size=700x199
2026-12-02 19:40:29 UTC  CROP  P10 P10_c01.jpg scan_box=890,2202,1321,2348 size=700x237
2026-12-02 19:40:30 UTC  CROP  P11 P11_c01.jpg scan_box=661,2316,1171,2452 size=700x187
2026-12-02 19:40:30 UTC  CROP  P13 P13_c01.jpg scan_box=1346,2443,1564,2539 size=700x308
2026-12-02 19:40:31 UTC  CROP  P14 P14_c01.jpg scan_box=1603,2433,1843,2540 size=700x312
2026-12-02 19:40:32 UTC  CROP  P15 P15_c01.jpg scan_box=1351,2518,1527,2604 size=700x342
2026-12-02 19:40:32 UTC  CROP  P16 P16_c01.jpg scan_box=716,2605,1793,2676 size=700x46
2026-12-02 19:40:33 UTC  CROP  P17 P17_c01.jpg scan_box=668,2667,1684,2731 size=700x44
2026-12-02 19:40:34 UTC  CROP  P18 P18_c01.jpg scan_box=37,857,316,1171 size=622x700 on=G02
2026-12-02 19:40:34 UTC  CROP  P19 P19_c01.jpg scan_box=36,1922,272,2092 size=700x504 on=G03
2026-12-02 19:40:35 UTC  CROP  P03 P03_c04.jpg scan_box=918,1309,1158,1430 size=700x353
2026-12-02 19:40:35 UTC  CROP  P05 P05_c03.jpg scan_box=1280,1810,1822,1908 size=700x127
2026-12-02 19:42:44 UTC  READINGS  places=18 letters=33 seen_sha256=651b5d60cc06c423028de8acd101e1e8bf53d7606b2d4041973ac4c2d9009f89
2026-12-02 19:47:43 UTC  APPLY-STOPPED  rows P03 and P18 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:48:29 UTC  APPLY-STOPPED  rows P03 and P18 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 19:48:29 UTC  APPLY  places=18 changed=14 page_sha256=c1aaf209b20fa975ea14bb07241be12fb0dc5041893210dc6c7924ad462f267f answers_sha256=40a42e6743f225f0ae2a3ea58e351fbdec298fc2e4169b14d98f97fee88bc3e8 unknown_commands=1
2026-12-02 19:48:30 UTC  DONE  all conditions hold
2026-12-02 19:49:20 UTC  APPLY  places=18 changed=14 page_sha256=7a68c84879e144402586999d5f899fcf70c6f86d6079c9350f3b04081eb42551 answers_sha256=6df7ec398f12e79e8d90a048e4eaffee6036893a7c3b593bbf62bdebc1ba8af3 unknown_commands=0
2026-12-02 19:49:20 UTC  DONE  all conditions hold
2026-12-02 20:03:57 UTC  DONE  all conditions hold
```
