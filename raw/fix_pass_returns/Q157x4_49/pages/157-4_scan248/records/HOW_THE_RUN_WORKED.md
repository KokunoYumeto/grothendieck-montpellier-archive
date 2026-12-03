# How the run worked: Q157x4_49_157-4_248

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_49_157-4_248

Page: cote 157-4, scan 248. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:30 UTC.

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
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:44 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=25
2026-12-03 15:42:11 UTC  CROP  P01 P01_c01.jpg scan_box=241,97,403,167 size=700x302
2026-12-03 15:42:11 UTC  CROP  P02 P02_c01.jpg scan_box=434,177,567,267 size=700x474
2026-12-03 15:42:11 UTC  CROP  P03 P03_c01.jpg scan_box=1392,150,1625,249 size=700x297
2026-12-03 15:42:12 UTC  CROP  P04 P04_c01.jpg scan_box=466,269,619,356 size=700x398
2026-12-03 15:42:12 UTC  CROP  P05 P05_c01.jpg scan_box=213,446,453,544 size=700x286
2026-12-03 15:42:12 UTC  CROP  P06 P06_c01.jpg scan_box=1118,392,1605,498 size=700x152
2026-12-03 15:42:12 UTC  CROP  P07 P07_c01.jpg scan_box=930,502,1019,562 size=700x472
2026-12-03 15:42:13 UTC  CROP  P12 P12_c01.jpg scan_box=716,902,1018,1005 size=700x239
2026-12-03 15:42:13 UTC  CROP  P14 P14_c01.jpg scan_box=217,1097,762,1236 size=700x179
2026-12-03 15:42:13 UTC  CROP  P15 P15_c01.jpg scan_box=771,1016,1080,1154 size=700x313
2026-12-03 15:42:13 UTC  CROP  P20 P20_c01.jpg scan_box=1123,1844,1448,1991 size=700x317
2026-12-03 15:42:14 UTC  CROP  P24 P24_c01.jpg scan_box=307,2218,825,2343 size=700x169
2026-12-03 15:42:14 UTC  CROP  P25 P25_c01.jpg scan_box=1055,2166,1257,2250 size=700x291
2026-12-03 15:42:14 UTC  CROP  P26 P26_c01.jpg scan_box=16,537,387,1081 size=477x700 on=G02
2026-12-03 15:44:18 UTC  CROP  P12 P12_c02.jpg scan_box=848,851,1178,954 size=700x218
2026-12-03 15:44:18 UTC  CROP  P26 P26_c02.jpg scan_box=19,478,428,922 size=645x700 on=G02
2026-12-03 15:45:58 UTC  READINGS  places=14 letters=14 seen_sha256=c10a4b5e272dc6b209fd2474024cfa480981de149503f8a8923f322af3fb20a8
2026-12-03 15:49:39 UTC  CROP  X01 X01_c01.jpg scan_box=897,2026,1134,2139 size=700x334 on=G04
2026-12-03 15:52:10 UTC  APPLY  places=14 changed=13 page_sha256=a95e825ae73004b1b026d8f2708724d92cefd23c6a1e4bf00848fe4a129102c4 answers_sha256=1d61754d48423ba551a766c6e094d383f944fa5259c5c2adaff0027edea617bd unknown_commands=0
2026-12-03 15:52:11 UTC  DONE  all conditions hold
2026-12-03 15:55:30 UTC  DONE  all conditions hold
```
