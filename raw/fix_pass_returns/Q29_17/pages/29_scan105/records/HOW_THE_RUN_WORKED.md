# How the run worked: Q29_17_29_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_17_29_105

Page: cote 29, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 15:06:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:59:40 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=8
2026-12-03 15:01:45 UTC  CROP  P01 P01_c01.jpg scan_box=179,75,266,171 size=634x700
2026-12-03 15:01:45 UTC  CROP  P02 P02_c01.jpg scan_box=658,326,929,418 size=700x238
2026-12-03 15:01:45 UTC  CROP  P03 P03_c01.jpg scan_box=553,413,891,526 size=700x234
2026-12-03 15:01:46 UTC  CROP  P04 P04_c01.jpg scan_box=1064,430,1235,494 size=700x262
2026-12-03 15:01:46 UTC  CROP  P05 P05_c01.jpg scan_box=634,539,826,625 size=700x314
2026-12-03 15:01:46 UTC  CROP  P06 P06_c01.jpg scan_box=1074,489,1476,597 size=700x188
2026-12-03 15:01:46 UTC  CROP  P07 P07_c01.jpg scan_box=1117,636,1365,755 size=700x336
2026-12-03 15:01:46 UTC  CROP  P07 P07_c02.jpg scan_box=579,651,745,745 size=700x396
2026-12-03 15:01:47 UTC  CROP  P08 P08_c01.jpg scan_box=1358,733,1656,870 size=700x322
2026-12-03 15:01:47 UTC  CROP  P08 P08_c02.jpg scan_box=1051,757,1338,883 size=700x307
2026-12-03 15:01:47 UTC  CROP  P10 P10_c01.jpg scan_box=315,1066,391,1143 size=691x700
2026-12-03 15:01:47 UTC  CROP  P11 P11_c01.jpg scan_box=537,994,619,1080 size=667x700
2026-12-03 15:01:47 UTC  CROP  P12 P12_c01.jpg scan_box=182,1445,271,1526 size=700x637
2026-12-03 15:01:48 UTC  CROP  P13 P13_c01.jpg scan_box=766,1925,1224,2077 size=700x232 on=G02
2026-12-03 15:01:48 UTC  CROP  P14 P14_c01.jpg scan_box=525,1925,710,2064 size=700x526 on=G02
2026-12-03 15:01:48 UTC  CROP  P15 P15_c01.jpg scan_box=998,1896,1094,1946 size=700x365 on=G02
2026-12-03 15:01:48 UTC  CROP  P16 P16_c01.jpg scan_box=1000,1862,1089,1920 size=700x456 on=G02
2026-12-03 15:01:48 UTC  CROP  P17 P17_c01.jpg scan_box=866,1851,957,1929 size=700x600 on=G02
2026-12-03 15:01:49 UTC  CROP  P18 P18_c01.jpg scan_box=767,1751,1077,1850 size=700x224 on=G02
2026-12-03 15:01:49 UTC  CROP  P19 P19_c01.jpg scan_box=583,1754,725,1855 size=700x498 on=G02
2026-12-03 15:03:02 UTC  READINGS  places=19 letters=38 seen_sha256=d2b8b9533046a2b6474190a9e44934bac662e1a1d31a6e0e948bd50f99bdc3c3
2026-12-03 15:04:00 UTC  CROP  P08 P08_c03.jpg scan_box=1254,1004,1588,1083 size=700x166
2026-12-03 15:04:01 UTC  CROP  P18 P18_c02.jpg scan_box=766,1756,879,1833 size=700x477 on=G02
2026-12-03 15:06:03 UTC  APPLY  places=19 changed=4 page_sha256=4eeed96ff0f5e3906cbbbba7b2ed910222b45cae8e24c48bfc4916d2708e2db1 answers_sha256=971f7a339a31af1a33ce60a93e2459b203a52a48ccadb5561cd6670957d2e87b unknown_commands=0
2026-12-03 15:06:03 UTC  DONE  all conditions hold
```
