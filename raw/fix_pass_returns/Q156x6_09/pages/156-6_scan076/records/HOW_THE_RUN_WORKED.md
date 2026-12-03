# How the run worked: Q156x6_09_156-6_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_09_156-6_076

Page: cote 156-6, scan 76. Written by tools/done.py from out/progress.log, 2026-12-03 14:21:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:12 UTC  PLACES  places=15 pictures=5 his=1 placed_by_map=26
2026-12-03 14:18:12 UTC  CROP  P01 P01_c01.jpg scan_box=284,239,505,303 size=700x203
2026-12-03 14:18:12 UTC  CROP  P02 P02_c01.jpg scan_box=668,233,928,293 size=700x162
2026-12-03 14:18:13 UTC  CROP  P03 P03_c01.jpg scan_box=278,336,642,418 size=700x158
2026-12-03 14:18:13 UTC  CROP  P04 P04_c01.jpg scan_box=931,316,1478,428 size=700x143
2026-12-03 14:18:13 UTC  CROP  P05 P05_c01.jpg scan_box=766,592,1252,726 size=700x193
2026-12-03 14:18:13 UTC  CROP  P08 P08_c01.jpg scan_box=923,683,1630,808 size=700x124
2026-12-03 14:18:13 UTC  CROP  P09 P09_c01.jpg scan_box=259,920,608,1053 size=700x267
2026-12-03 14:18:13 UTC  CROP  P11 P11_c01.jpg scan_box=1289,1113,1490,1229 size=700x404
2026-12-03 14:18:14 UTC  CROP  P12 P12_c01.jpg scan_box=269,1282,394,1387 size=700x588
2026-12-03 14:18:14 UTC  CROP  P15 P15_c01.jpg scan_box=490,1381,708,1473 size=700x295
2026-12-03 14:18:14 UTC  CROP  P20 P20_c01.jpg scan_box=494,1627,633,1694 size=700x337
2026-12-03 14:18:14 UTC  CROP  P22 P22_c01.jpg scan_box=1266,1676,1567,1751 size=700x174
2026-12-03 14:18:14 UTC  CROP  P23 P23_c01.jpg scan_box=275,1830,606,1936 size=700x224
2026-12-03 14:18:14 UTC  CROP  P25 P25_c01.jpg scan_box=897,1900,1356,1998 size=700x149
2026-12-03 14:18:15 UTC  CROP  P26 P26_c01.jpg scan_box=839,2182,1092,2347 size=700x457
2026-12-03 14:18:15 UTC  CROP  P26 P26_c02.jpg scan_box=1325,2180,1566,2283 size=700x299
2026-12-03 14:18:49 UTC  CROP  P08 P08_c02.jpg scan_box=268,816,617,934 size=700x237
2026-12-03 14:19:45 UTC  READINGS  places=15 letters=28 seen_sha256=e2566053bf503cb7a4303fb8c5f9eef39b5cf10d1edf98749584e59f55d7bffd
2026-12-03 14:21:50 UTC  APPLY  places=15 changed=8 page_sha256=5cab74e69b499d89b1461d7ce778faddd6b7a6c18cbfde3fbeab430bde88848a answers_sha256=8e057e21aa17d4a76ab9b50f8c83e9ed7a955f60e546e62c02d396f394dbd5c5 unknown_commands=0
2026-12-03 14:21:50 UTC  DONE  all conditions hold
```
