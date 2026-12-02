# How the run worked: P79_27_79_254

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_27_79_254

Page: cote 79, scan 254. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:23 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=15
2026-12-01 18:42:18 UTC  CROP  P01 P01_c01.jpg scan_box=524,145,938,310 size=700x279
2026-12-01 18:42:18 UTC  CROP  P04 P04_c01.jpg scan_box=301,813,683,928 size=700x211
2026-12-01 18:42:19 UTC  CROP  P05 P05_c01.jpg scan_box=713,777,870,907 size=700x580
2026-12-01 18:42:19 UTC  CROP  P08 P08_c01.jpg scan_box=475,1225,976,1320 size=700x133
2026-12-01 18:42:20 UTC  CROP  P08 P08_c02.jpg scan_box=460,1356,1209,1513 size=700x147
2026-12-01 18:42:21 UTC  CROP  P08 P08_c03.jpg scan_box=454,1513,1182,1708 size=700x188
2026-12-01 18:42:21 UTC  CROP  P09 P09_c01.jpg scan_box=426,1747,557,1824 size=700x411
2026-12-01 18:42:22 UTC  CROP  P10 P10_c01.jpg scan_box=854,1734,1156,1809 size=700x174
2026-12-01 18:42:22 UTC  CROP  P11 P11_c01.jpg scan_box=285,2050,499,2136 size=700x281
2026-12-01 18:42:22 UTC  CROP  P12 P12_c01.jpg scan_box=921,1998,1069,2114 size=700x549
2026-12-01 18:42:23 UTC  CROP  P13 P13_c01.jpg scan_box=566,2044,1100,2192 size=700x194
2026-12-01 18:42:24 UTC  CROP  P13 P13_c02.jpg scan_box=1139,2017,1580,2145 size=700x203
2026-12-01 18:42:25 UTC  CROP  P14 P14_c01.jpg scan_box=1180,2148,1249,2208 size=700x609
2026-12-01 18:42:26 UTC  CROP  P15 P15_c01.jpg scan_box=442,2220,1143,2328 size=700x108
2026-12-01 18:42:27 UTC  CROP  P16 P16_c01.jpg scan_box=16,2023,307,2335 size=653x700 on=G05
2026-12-01 18:42:27 UTC  CROP  P16 P16_c02.jpg scan_box=110,2144,341,2335 size=700x579 on=G05
2026-12-01 18:43:40 UTC  READINGS  places=12 letters=24 seen_sha256=8a0dbedc221b7586bd6d82b26b9cc812580877e91b2a438447983ee843ab1f17
2026-12-02 07:58:48 UTC  CROP  P01 P01_c02.jpg scan_box=262,152,351,228 size=700x598
2026-12-02 08:02:16 UTC  APPLY  places=12 changed=6 page_sha256=15afc288f830ca90e15448e1bd0e231832c5f92895378d2b5d517562a2769663 answers_sha256=401f978b6208eccb4af1b2399f42bc317e4ad97137054da827bb05fabc4a89fd unknown_commands=0
2026-12-02 08:02:17 UTC  DONE  all conditions hold
2026-12-02 08:32:17 UTC  READINGS  places=12 letters=24 seen_sha256=f0330a904afa25edf069a5f111d59ad41f59c526adb78d48cd925a6c87e7df84
2026-12-02 08:32:17 UTC  APPLY  places=12 changed=6 page_sha256=15afc288f830ca90e15448e1bd0e231832c5f92895378d2b5d517562a2769663 answers_sha256=401f978b6208eccb4af1b2399f42bc317e4ad97137054da827bb05fabc4a89fd unknown_commands=0
2026-12-02 08:32:17 UTC  DONE  all conditions hold
2026-12-02 08:35:58 UTC  DONE  all conditions hold
```
