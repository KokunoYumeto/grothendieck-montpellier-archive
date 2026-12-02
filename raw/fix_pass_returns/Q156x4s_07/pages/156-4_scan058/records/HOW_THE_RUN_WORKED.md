# How the run worked: Q156x4s_07_156-4_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_07_156-4_058

Page: cote 156-4, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 15:42:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:36:45 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=24
2026-12-02 15:37:33 UTC  CROP  P02 P02_c01.jpg scan_box=857,354,1019,436 size=700x354
2026-12-02 15:37:34 UTC  CROP  P03 P03_c01.jpg scan_box=1398,339,1643,438 size=700x283
2026-12-02 15:37:34 UTC  CROP  P04 P04_c01.jpg scan_box=1021,522,1593,623 size=700x124
2026-12-02 15:37:34 UTC  CROP  P05 P05_c01.jpg scan_box=1030,586,1473,692 size=700x167
2026-12-02 15:37:34 UTC  CROP  P06 P06_c01.jpg scan_box=293,669,783,768 size=700x141
2026-12-02 15:37:34 UTC  CROP  P07 P07_c01.jpg scan_box=727,766,1307,849 size=700x100
2026-12-02 15:37:35 UTC  CROP  P08 P08_c01.jpg scan_box=316,971,611,1103 size=700x313
2026-12-02 15:37:35 UTC  CROP  P12 P12_c01.jpg scan_box=565,1297,711,1361 size=700x307
2026-12-02 15:37:35 UTC  CROP  P13 P13_c01.jpg scan_box=1365,1223,1618,1293 size=700x194
2026-12-02 15:37:35 UTC  CROP  P16 P16_c01.jpg scan_box=255,1816,767,2007 size=700x261
2026-12-02 15:37:35 UTC  CROP  P16 P16_c02.jpg scan_box=855,1905,1660,2012 size=700x93
2026-12-02 15:37:35 UTC  CROP  P16 P16_c03.jpg scan_box=289,2050,890,2176 size=700x147
2026-12-02 15:37:36 UTC  CROP  P18 P18_c01.jpg scan_box=350,2229,532,2305 size=700x292
2026-12-02 15:37:36 UTC  CROP  P21 P21_c01.jpg scan_box=542,2254,1083,2341 size=700x113
2026-12-02 15:37:36 UTC  CROP  P23 P23_c01.jpg scan_box=1441,2230,1666,2300 size=700x218
2026-12-02 15:37:36 UTC  CROP  P24 P24_c01.jpg scan_box=1288,2286,1656,2342 size=700x107
2026-12-02 15:39:00 UTC  READINGS  places=14 letters=19 seen_sha256=d29fe0e934f183f8297b7864558b106790894b4d2061c9f16bc0629051e7b4ee
2026-12-02 15:40:43 UTC  CROP  P03 P03_c02.jpg scan_box=606,446,1149,542 size=700x124
2026-12-02 15:42:54 UTC  APPLY  places=14 changed=10 page_sha256=66e1dac87d246a1352954e5f4b37b2834651e1e2c113ff988d166f144ce3abf9 answers_sha256=7edf5f55cf5a38af69beef84c586177a163951a979b6d79df1c675835c49102f unknown_commands=0
2026-12-02 15:42:54 UTC  DONE  all conditions hold
```
