# How the run worked: Q130_05_130_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_05_130_040

Page: cote 130, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:05 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-02 12:57:35 UTC  CROP  P01 P01_c01.jpg scan_box=276,102,634,218 size=700x227
2026-12-02 12:57:36 UTC  CROP  P03 P03_c01.jpg scan_box=751,255,884,344 size=700x468
2026-12-02 12:57:36 UTC  CROP  P05 P05_c01.jpg scan_box=1118,484,1340,599 size=700x363
2026-12-02 12:57:37 UTC  CROP  P06 P06_c01.jpg scan_box=1118,942,1623,1064 size=700x169
2026-12-02 12:57:38 UTC  CROP  P07 P07_c01.jpg scan_box=1019,1207,1637,1329 size=700x138
2026-12-02 12:57:38 UTC  CROP  P09 P09_c01.jpg scan_box=1110,1398,1625,1517 size=700x162
2026-12-02 12:57:39 UTC  CROP  P10 P10_c01.jpg scan_box=924,1554,1176,1632 size=700x217
2026-12-02 12:57:39 UTC  CROP  P11 P11_c01.jpg scan_box=347,1664,513,1750 size=700x363
2026-12-02 12:57:40 UTC  CROP  P15 P15_c01.jpg scan_box=1509,1859,1651,1943 size=700x414
2026-12-02 12:57:41 UTC  CROP  P16 P16_c01.jpg scan_box=1156,1960,1285,2027 size=700x364
2026-12-02 12:57:41 UTC  CROP  P17 P17_c01.jpg scan_box=549,2013,1013,2094 size=700x122
2026-12-02 12:57:42 UTC  CROP  P18 P18_c01.jpg scan_box=515,2082,585,2135 size=700x530
2026-12-02 12:57:42 UTC  CROP  P19 P19_c01.jpg scan_box=736,2079,865,2132 size=700x288
2026-12-02 12:59:45 UTC  CROP  P06 P06_c02.jpg scan_box=1281,715,1565,815 size=700x246
2026-12-02 12:59:46 UTC  CROP  P17 P17_c02.jpg scan_box=887,2018,1019,2054 size=700x191
2026-12-02 12:59:47 UTC  CROP  P03 P03_c02.jpg scan_box=1345,1599,1425,1650 size=700x446 on=G03
2026-12-02 13:00:34 UTC  READINGS  places=13 letters=24 seen_sha256=e31b62ad89672c9c8badc1bf52058fe53728183237459f4eab2a7b646de4bb5a
2026-12-02 13:02:30 UTC  CROP  P07 P07_c02.jpg scan_box=1168,1207,1460,1312 size=700x252
2026-12-02 13:03:17 UTC  CROP  X01 X01_c01.jpg scan_box=893,1450,1093,1544 size=700x329 on=G03
2026-12-02 13:05:09 UTC  APPLY  places=13 changed=7 page_sha256=1f0d839650ddcc3e5b3ea80c0dfa819ed329faf2765703503c2a2960f66a9b72 answers_sha256=f8fa322df44853898d0a14274d984992866a48ca9e2e727e3e3b808ea68e494c unknown_commands=0
2026-12-02 13:05:09 UTC  DONE  all conditions hold
2026-12-02 13:07:15 UTC  DONE  all conditions hold
```
