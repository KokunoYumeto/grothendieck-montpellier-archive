# How the run worked: Q121_04_121_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_04_121_035

Page: cote 121, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:20:25 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=20
2026-12-02 11:21:35 UTC  CROP  P01 P01_c01.jpg scan_box=1297,110,1418,204 size=700x544
2026-12-02 11:21:36 UTC  CROP  P03 P03_c01.jpg scan_box=1368,169,1673,262 size=700x213
2026-12-02 11:21:36 UTC  CROP  P04 P04_c01.jpg scan_box=427,289,629,330 size=700x142
2026-12-02 11:21:36 UTC  CROP  P05 P05_c01.jpg scan_box=467,320,583,403 size=700x501
2026-12-02 11:21:36 UTC  CROP  P07 P07_c01.jpg scan_box=686,774,1093,841 size=700x115
2026-12-02 11:21:36 UTC  CROP  P10 P10_c01.jpg scan_box=898,1633,1041,1725 size=700x450
2026-12-02 11:21:36 UTC  CROP  P12 P12_c01.jpg scan_box=328,1815,565,1945 size=700x384
2026-12-02 11:21:36 UTC  CROP  P13 P13_c01.jpg scan_box=1071,1897,1168,1985 size=700x635
2026-12-02 11:21:37 UTC  CROP  P14 P14_c01.jpg scan_box=335,2036,415,2112 size=700x665
2026-12-02 11:21:37 UTC  CROP  P18 P18_c01.jpg scan_box=329,2272,807,2334 size=700x91
2026-12-02 11:21:37 UTC  CROP  P19 P19_c01.jpg scan_box=814,2243,1027,2332 size=700x292
2026-12-02 11:21:37 UTC  CROP  P20 P20_c01.jpg scan_box=1405,2160,1623,2312 size=700x488
2026-12-02 11:23:18 UTC  READINGS  places=13 letters=26 seen_sha256=3095bdeb680298f6aae278876a1e383099d1d6a483a0e4b739bc401aa5df37c8
2026-12-02 11:24:44 UTC  CROP  X01 X01_c01.jpg scan_box=1483,944,1600,1026 size=700x491 on=G04
2026-12-02 11:24:44 UTC  CROP  X02 X02_c01.jpg scan_box=981,2109,1073,2180 size=700x540 on=G06
2026-12-02 11:28:10 UTC  APPLY  places=13 changed=4 page_sha256=1788ee8ffa331d3ef6cba8929db709cbe34fb4bf8b835f920ef09d95def3003d answers_sha256=c6e3af23040da7a55ee9bd80346058dc2ce123f8e2e07751434799871b172768 unknown_commands=0
2026-12-02 11:28:10 UTC  DONE  all conditions hold
2026-12-02 12:05:29 UTC  DONE  all conditions hold
```
