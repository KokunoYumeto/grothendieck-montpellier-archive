# How the run worked: Q64_05_64_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_05_64_151

Page: cote 64, scan 151. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:36:36 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=11
2026-12-03 08:37:41 UTC  CROP  P01 P01_c01.jpg scan_box=394,139,496,246 size=667x700
2026-12-03 08:37:41 UTC  CROP  P02 P02_c01.jpg scan_box=929,145,1308,246 size=700x187
2026-12-03 08:37:41 UTC  CROP  P05 P05_c01.jpg scan_box=528,710,698,826 size=700x478
2026-12-03 08:37:41 UTC  CROP  P06 P06_c01.jpg scan_box=566,1092,945,1222 size=700x240
2026-12-03 08:37:42 UTC  CROP  P06 P06_c02.jpg scan_box=1175,1047,1661,1203 size=700x225
2026-12-03 08:37:42 UTC  CROP  P07 P07_c01.jpg scan_box=368,1209,1056,1358 size=700x152
2026-12-03 08:37:42 UTC  CROP  P08 P08_c01.jpg scan_box=1166,1415,1303,1520 size=700x536
2026-12-03 08:37:42 UTC  CROP  P09 P09_c01.jpg scan_box=528,1758,715,1899 size=700x528
2026-12-03 08:37:42 UTC  CROP  P09 P09_c02.jpg scan_box=1111,1703,1597,1852 size=700x215
2026-12-03 08:37:42 UTC  CROP  P10 P10_c01.jpg scan_box=813,1943,1427,2095 size=700x173
2026-12-03 08:37:42 UTC  CROP  P11 P11_c01.jpg scan_box=1379,2045,1582,2199 size=700x531
2026-12-03 08:37:43 UTC  CROP  P12 P12_c01.jpg scan_box=17,2007,377,2342 size=700x651 on=G02
2026-12-03 08:37:43 UTC  CROP  P12 P12_c02.jpg scan_box=264,1854,705,2178 size=700x514 on=G02
2026-12-03 08:37:43 UTC  CROP  X01 X01_c01.jpg scan_box=558,153,756,276 size=700x435 on=G01
2026-12-03 08:39:04 UTC  READINGS  places=10 letters=19 seen_sha256=5fff9084bf21f47808133620e96b49d3102a6e6d2e566f0bb044ab1c480a6081
2026-12-03 08:43:28 UTC  APPLY-STOPPED  rows P10 and P12 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:44:22 UTC  APPLY-STOPPED  rows P10 and P12 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:45:00 UTC  APPLY  places=10 changed=5 page_sha256=2467b9fcaa615cd8b3b374a6bf164146ecbfa72f372adafbaec4c3df6b3450a8 answers_sha256=f4637b0ec361e8f5a96935556c29b8976f737c9aae366747183f820d183605b4 unknown_commands=0
2026-12-03 08:45:00 UTC  DONE  all conditions hold
2026-12-03 08:45:45 UTC  DONE  all conditions hold
```
