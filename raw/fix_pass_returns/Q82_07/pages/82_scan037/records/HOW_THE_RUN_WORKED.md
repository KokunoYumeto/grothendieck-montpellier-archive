# How the run worked: Q82_07_82_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_07_82_037

Page: cote 82, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 08:40:05 UTC.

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
| a letter | 6 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:33:21 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-03 08:34:38 UTC  CROP  P01 P01_c01.jpg scan_box=264,85,460,169 size=700x300
2026-12-03 08:34:38 UTC  CROP  P02 P02_c01.jpg scan_box=786,24,990,121 size=700x333
2026-12-03 08:34:39 UTC  CROP  P02 P02_c02.jpg scan_box=1052,106,1387,179 size=700x153
2026-12-03 08:34:39 UTC  CROP  P03 P03_c01.jpg scan_box=832,205,1097,290 size=700x225
2026-12-03 08:34:39 UTC  CROP  P03 P03_c02.jpg scan_box=281,184,379,271 size=700x621
2026-12-03 08:34:39 UTC  CROP  P04 P04_c01.jpg scan_box=964,496,1263,585 size=700x208
2026-12-03 08:34:39 UTC  CROP  P05 P05_c01.jpg scan_box=908,819,1126,930 size=700x356
2026-12-03 08:34:39 UTC  CROP  P05 P05_c02.jpg scan_box=1301,812,1446,914 size=700x492
2026-12-03 08:34:40 UTC  CROP  P07 P07_c01.jpg scan_box=501,1345,730,1458 size=700x345
2026-12-03 08:34:40 UTC  CROP  P08 P08_c01.jpg scan_box=1314,1321,1618,1456 size=700x311
2026-12-03 08:34:40 UTC  CROP  P09 P09_c01.jpg scan_box=386,1493,465,1577 size=658x700
2026-12-03 08:34:40 UTC  CROP  P10 P10_c01.jpg scan_box=760,1500,882,1573 size=700x419
2026-12-03 08:34:40 UTC  CROP  P12 P12_c01.jpg scan_box=658,1676,1187,1782 size=700x140
2026-12-03 08:34:40 UTC  CROP  P14 P14_c01.jpg scan_box=676,1907,830,1988 size=700x368
2026-12-03 08:34:41 UTC  CROP  P15 P15_c01.jpg scan_box=1244,1894,1347,1970 size=700x517
2026-12-03 08:34:41 UTC  CROP  P17 P17_c01.jpg scan_box=1088,2085,1199,2169 size=700x530
2026-12-03 08:36:05 UTC  READINGS  places=14 letters=28 seen_sha256=f4d7ee8b5990abb0bde012985adc50ef7db208515100ec9042605f8924bb8845
2026-12-03 08:38:22 UTC  CROP  X01 X01_c01.jpg scan_box=865,1070,986,1142 size=700x417 on=G04
2026-12-03 08:40:05 UTC  APPLY  places=14 changed=5 page_sha256=d02bf5777fd840785318254b2409658a21959ec713e91d943f8b7396ebc9288c answers_sha256=c9b6fbe416111c6a8bf24ddf71481013361853a5a36e9d699b9a7481176c3e73 unknown_commands=0
2026-12-03 08:40:05 UTC  DONE  all conditions hold
```
