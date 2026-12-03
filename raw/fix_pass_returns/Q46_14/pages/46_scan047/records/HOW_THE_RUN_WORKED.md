# How the run worked: Q46_14_46_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_14_46_047

Page: cote 46, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:46:00 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=19
2026-12-03 20:46:11 UTC  CROP  P02 P02_c01.jpg scan_box=499,74,953,231 size=700x242
2026-12-03 20:46:11 UTC  CROP  P05 P05_c01.jpg scan_box=692,656,902,790 size=700x447
2026-12-03 20:46:11 UTC  CROP  P06 P06_c01.jpg scan_box=181,671,521,791 size=700x247 on=G02
2026-12-03 20:46:11 UTC  CROP  P06 P06_c02.jpg scan_box=182,780,467,1028 size=700x609 on=G02
2026-12-03 20:46:11 UTC  CROP  P07 P07_c01.jpg scan_box=271,1028,397,1166 size=639x700
2026-12-03 20:46:11 UTC  CROP  P08 P08_c01.jpg scan_box=1071,937,1644,1044 size=700x131
2026-12-03 20:46:11 UTC  CROP  P08 P08_c02.jpg scan_box=1113,1027,1627,1162 size=700x184
2026-12-03 20:46:12 UTC  CROP  P09 P09_c01.jpg scan_box=963,1228,1146,1316 size=700x337
2026-12-03 20:46:12 UTC  CROP  P10 P10_c01.jpg scan_box=321,1383,742,1497 size=700x190
2026-12-03 20:46:12 UTC  CROP  P13 P13_c01.jpg scan_box=1056,1780,1488,1896 size=700x188
2026-12-03 20:46:21 UTC  CROP  P14 P14_c01.jpg scan_box=586,1873,1041,1996 size=700x189
2026-12-03 20:46:21 UTC  CROP  P15 P15_c01.jpg scan_box=938,1871,1425,2017 size=700x210
2026-12-03 20:46:21 UTC  CROP  P16 P16_c01.jpg scan_box=1358,1961,1634,2064 size=700x261
2026-12-03 20:46:21 UTC  CROP  P18 P18_c01.jpg scan_box=763,2074,1014,2139 size=700x181
2026-12-03 20:46:21 UTC  CROP  P19 P19_c01.jpg scan_box=933,2071,1580,2139 size=700x74
2026-12-03 20:46:21 UTC  CROP  P20 P20_c01.jpg scan_box=33,1062,312,1399 size=580x700
2026-12-03 20:46:21 UTC  CROP  P21 P21_c01.jpg scan_box=16,1773,375,1985 size=700x413
2026-12-03 20:46:22 UTC  CROP  P22 P22_c01.jpg scan_box=16,1895,375,2132 size=700x462
2026-12-03 20:46:22 UTC  CROP  P22 P22_c02.jpg scan_box=738,567,1351,648 size=700x92 on=page.jpg
2026-12-03 20:46:54 UTC  READINGS  places=16 letters=31 seen_sha256=831ac283198336a89842402a3b2f69d509a682ede36167267af7b97bc600e882
2026-12-03 20:47:39 UTC  APPLY-STOPPED  rows P15 and P21 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:47:49 UTC  APPLY  places=16 changed=7 page_sha256=91bfa7477697fb9f8feda5dde9e18b75bf00b4901e0e1f16b0eb58cc183a41c4 answers_sha256=8a3822b1d3bcfd770075dc7849e4ff47e6c6f18eaaf89623b7fc4de7b81e20f4 unknown_commands=0
2026-12-03 20:47:49 UTC  DONE  all conditions hold
2026-12-03 20:48:09 UTC  DONE  all conditions hold
```
