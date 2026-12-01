# How the run worked: R78_04_78_116

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R78_04_78_116

Page: cote 78, scan 116. Written by tools/done.py from out/progress.log, 2026-12-01 18:03:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 9 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:46:43 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=11
2026-12-01 17:47:28 UTC  CROP  P01 P01_c01.jpg scan_box=345,71,470,164 size=700x521
2026-12-01 17:47:28 UTC  CROP  P02 P02_c01.jpg scan_box=1011,56,1281,140 size=700x218 on=page.jpg
2026-12-01 17:47:29 UTC  CROP  P05 P05_c01.jpg scan_box=406,433,490,517 size=700x700
2026-12-01 17:47:29 UTC  CROP  P06 P06_c01.jpg scan_box=676,391,946,490 size=700x257
2026-12-01 17:47:29 UTC  CROP  P07 P07_c01.jpg scan_box=909,442,1438,544 size=700x135
2026-12-01 17:47:29 UTC  CROP  P08 P08_c01.jpg scan_box=1278,692,1664,837 size=700x263
2026-12-01 17:47:30 UTC  CROP  P09 P09_c01.jpg scan_box=1031,969,1606,1114 size=700x177
2026-12-01 17:47:30 UTC  CROP  P11 P11_c01.jpg scan_box=452,1458,621,1558 size=700x414
2026-12-01 17:47:30 UTC  CROP  P12 P12_c01.jpg scan_box=899,1534,1373,1665 size=700x193
2026-12-01 17:47:31 UTC  CROP  P14 P14_c01.jpg scan_box=252,2049,870,2222 size=700x196
2026-12-01 17:47:31 UTC  CROP  P15 P15_c01.jpg scan_box=808,2229,1313,2361 size=700x183
2026-12-01 17:47:59 UTC  READINGS  places=11 letters=22 seen_sha256=65acb47fc74ee704dc67163b2d874d4592293ed84dae50f279c188dfc5e61c7b
2026-12-01 17:48:31 UTC  CROP  P09 P09_c02.jpg scan_box=1260,1189,1570,1281 size=700x208
2026-12-01 17:48:33 UTC  CROP  P14 P14_c02.jpg scan_box=1039,2040,1645,2208 size=700x194
2026-12-01 17:49:34 UTC  APPLY  places=11 changed=2 page_sha256=52569b3cb046375c0805c82d3d9379cb3c3225c70f629ef9d16a2abec7c1e757 answers_sha256=950c2e5a4d0eed06d83bda3d03395818867b52ef28a3128a37fcaf9dc043698d unknown_commands=0
2026-12-01 17:49:34 UTC  DONE  all conditions hold
2026-12-01 18:03:00 UTC  DONE  all conditions hold
2026-12-01 18:03:54 UTC  DONE  all conditions hold
```
