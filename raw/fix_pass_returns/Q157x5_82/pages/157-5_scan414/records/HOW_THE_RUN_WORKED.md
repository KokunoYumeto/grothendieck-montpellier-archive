# How the run worked: Q157x5_82_157-5_414

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_82_157-5_414

Page: cote 157-5, scan 414. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:56 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=29
2026-12-03 15:46:28 UTC  CROP  P01 P01_c01.jpg scan_box=660,22,777,90 size=700x407
2026-12-03 15:46:29 UTC  CROP  P03 P03_c01.jpg scan_box=808,111,938,216 size=700x565
2026-12-03 15:46:30 UTC  CROP  P04 P04_c01.jpg scan_box=1187,95,1339,183 size=700x405
2026-12-03 15:46:31 UTC  CROP  P06 P06_c01.jpg scan_box=850,372,1074,459 size=700x272
2026-12-03 15:46:32 UTC  CROP  P07 P07_c01.jpg scan_box=249,490,353,604 size=639x700
2026-12-03 15:46:33 UTC  CROP  P08 P08_c01.jpg scan_box=1001,451,1248,544 size=700x264
2026-12-03 15:46:34 UTC  CROP  P20 P20_c01.jpg scan_box=1405,1262,1529,1349 size=700x491
2026-12-03 15:46:34 UTC  CROP  P22 P22_c01.jpg scan_box=278,1594,962,1732 size=700x141
2026-12-03 15:46:35 UTC  CROP  P25 P25_c01.jpg scan_box=398,1879,486,1963 size=700x668
2026-12-03 15:46:36 UTC  CROP  P26 P26_c01.jpg scan_box=696,1870,943,1965 size=700x269
2026-12-03 15:46:36 UTC  CROP  P26 P26_c02.jpg scan_box=755,1952,1033,2102 size=700x378
2026-12-03 15:46:37 UTC  CROP  P27 P27_c01.jpg scan_box=562,2141,765,2224 size=700x286
2026-12-03 15:46:38 UTC  CROP  P28 P28_c01.jpg scan_box=1099,2179,1256,2265 size=700x383
2026-12-03 15:46:38 UTC  CROP  P29 P29_c01.jpg scan_box=291,2268,454,2347 size=700x339
2026-12-03 15:48:19 UTC  CROP  P26 P26_c03.jpg scan_box=494,1817,1066,1975 size=700x193
2026-12-03 15:49:08 UTC  READINGS  places=13 letters=13 seen_sha256=63caf0dbb22a2774852967d4c86fb7ca8c8e09b0765b9918d9c21957be31adec
2026-12-03 15:57:05 UTC  APPLY  places=13 changed=11 page_sha256=97d35ba1e68eef5d7834183e9307336deadf529476bfbe547f4d302b74523126 answers_sha256=2cc3ec10a9b1fc504051a625155d3108fbe36b70e4fbc035e30fcc6717509926 unknown_commands=0
2026-12-03 15:57:05 UTC  DONE  all conditions hold
2026-12-03 15:59:34 UTC  DONE  all conditions hold
2026-12-03 16:06:51 UTC  DONE  all conditions hold
```
