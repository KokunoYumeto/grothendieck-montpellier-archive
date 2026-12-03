# How the run worked: Q157x5_07_157-5_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_07_157-5_035

Page: cote 157-5, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:16 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=22
2026-12-03 15:26:37 UTC  CROP  P02 P02_c01.jpg scan_box=1465,299,1675,395 size=700x320
2026-12-03 15:26:38 UTC  CROP  P03 P03_c01.jpg scan_box=1211,351,1513,454 size=700x239
2026-12-03 15:26:39 UTC  CROP  P04 P04_c01.jpg scan_box=1055,468,1232,571 size=700x407
2026-12-03 15:26:39 UTC  CROP  P05 P05_c01.jpg scan_box=1235,482,1291,539 size=688x700
2026-12-03 15:26:40 UTC  CROP  P08 P08_c01.jpg scan_box=1392,556,1612,665 size=700x347
2026-12-03 15:26:40 UTC  CROP  P09 P09_c01.jpg scan_box=367,661,671,747 size=700x198
2026-12-03 15:26:41 UTC  CROP  P10 P10_c01.jpg scan_box=1042,616,1286,698 size=700x235
2026-12-03 15:26:42 UTC  CROP  P11 P11_c01.jpg scan_box=945,692,1477,827 size=700x178
2026-12-03 15:26:42 UTC  CROP  P12 P12_c01.jpg scan_box=639,849,728,942 size=670x700
2026-12-03 15:26:43 UTC  CROP  P13 P13_c01.jpg scan_box=1158,819,1291,903 size=700x442
2026-12-03 15:26:44 UTC  CROP  P15 P15_c01.jpg scan_box=1236,915,1338,986 size=700x487
2026-12-03 15:26:45 UTC  CROP  P16 P16_c01.jpg scan_box=710,1043,857,1328 size=361x700
2026-12-03 15:26:46 UTC  CROP  P16 P16_c02.jpg scan_box=983,1125,1147,1250 size=700x534
2026-12-03 15:26:46 UTC  CROP  P18 P18_c01.jpg scan_box=647,1870,865,1981 size=700x356
2026-12-03 15:26:47 UTC  CROP  P19 P19_c01.jpg scan_box=1037,2076,1277,2164 size=700x257
2026-12-03 15:26:48 UTC  CROP  P20 P20_c01.jpg scan_box=934,2146,1321,2242 size=700x174
2026-12-03 15:26:48 UTC  CROP  P21 P21_c01.jpg scan_box=397,2252,716,2333 size=700x178
2026-12-03 15:29:16 UTC  READINGS  places=16 letters=16 seen_sha256=a2c87170b43f41b38168426fa5298743a9358a291ca904cb6c1a61c2759b33bb
2026-12-03 15:31:42 UTC  CROP  X01 X01_c01.jpg scan_box=1367,298,1463,358 size=700x438 on=G02
2026-12-03 15:31:43 UTC  CROP  X02 X02_c01.jpg scan_box=257,1775,353,1834 size=700x430 on=G06
2026-12-03 15:31:43 UTC  CROP  X03 X03_c01.jpg scan_box=251,2278,365,2335 size=700x350 on=G06
2026-12-03 15:33:41 UTC  APPLY  places=16 changed=17 page_sha256=05325e6ae41f6207a3bfdd684e4b49e745b981589bc4346dad822871e48eabb8 answers_sha256=e27475c72b5b49071c8983b08888977ad96422bb937a9f22976e6d1fae39bba3 unknown_commands=0
2026-12-03 15:33:42 UTC  DONE  all conditions hold
```
