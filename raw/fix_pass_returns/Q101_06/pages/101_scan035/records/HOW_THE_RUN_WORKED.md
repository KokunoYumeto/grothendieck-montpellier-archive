# How the run worked: Q101_06_101_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_06_101_035

Page: cote 101, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:25:15 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 09:26:32 UTC  CROP  P01 P01_c01.jpg scan_box=427,49,683,113 size=700x175
2026-12-02 09:26:32 UTC  CROP  P01 P01_c02.jpg scan_box=440,122,691,180 size=700x162
2026-12-02 09:26:32 UTC  CROP  P02 P02_c01.jpg scan_box=462,199,735,264 size=700x167
2026-12-02 09:26:32 UTC  CROP  P04 P04_c01.jpg scan_box=279,280,362,348 size=700x573
2026-12-02 09:26:32 UTC  CROP  P05 P05_c01.jpg scan_box=484,280,833,347 size=700x134
2026-12-02 09:26:32 UTC  CROP  P06 P06_c01.jpg scan_box=971,279,1270,349 size=700x164
2026-12-02 09:26:33 UTC  CROP  P07 P07_c01.jpg scan_box=274,367,738,445 size=700x118
2026-12-02 09:26:33 UTC  CROP  P08 P08_c01.jpg scan_box=745,489,1206,567 size=700x118
2026-12-02 09:26:33 UTC  CROP  P09 P09_c01.jpg scan_box=618,601,1215,663 size=700x73
2026-12-02 09:26:33 UTC  CROP  P10 P10_c01.jpg scan_box=492,684,855,753 size=700x133
2026-12-02 09:26:33 UTC  CROP  P11 P11_c01.jpg scan_box=563,759,890,830 size=700x152
2026-12-02 09:26:33 UTC  CROP  P14 P14_c01.jpg scan_box=627,886,983,950 size=700x126
2026-12-02 09:26:34 UTC  CROP  P16 P16_c01.jpg scan_box=645,934,760,1002 size=700x414
2026-12-02 09:26:34 UTC  CROP  P17 P17_c01.jpg scan_box=1007,951,1231,1012 size=700x191
2026-12-02 09:26:34 UTC  CROP  P18 P18_c01.jpg scan_box=1397,960,1648,1016 size=700x156
2026-12-02 09:26:34 UTC  CROP  P20 P20_c01.jpg scan_box=1380,1271,1599,1338 size=700x214
2026-12-02 09:26:34 UTC  CROP  P23 P23_c01.jpg scan_box=406,1917,947,2007 size=700x116
2026-12-02 09:26:34 UTC  CROP  P25 P25_c01.jpg scan_box=1132,78,1684,235 size=700x199 on=G01
2026-12-02 09:28:00 UTC  READINGS  places=17 letters=34 seen_sha256=11199e7105fbc47467601f1cfd2dfcfbaa327ad006510901e4025b36cf1fe4c3
2026-12-02 09:29:35 UTC  CROP  P01 P01_c03.jpg scan_box=1267,270,1363,343 size=700x532 on=G01
2026-12-02 09:31:15 UTC  APPLY  places=17 changed=7 page_sha256=5bbe5ff9f85c14a11157eda7e4a6b636213fcefc1b92a1605d792c0eed22b75c answers_sha256=b55cf7dd6b920740eaa49bc2d2f6ae28124b1b33403f161a4486849c45103cc2 unknown_commands=0
2026-12-02 09:31:15 UTC  DONE  all conditions hold
2026-12-02 09:43:32 UTC  DONE  all conditions hold
```
