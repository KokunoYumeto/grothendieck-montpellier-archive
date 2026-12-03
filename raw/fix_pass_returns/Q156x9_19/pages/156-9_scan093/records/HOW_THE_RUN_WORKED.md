# How the run worked: Q156x9_19_156-9_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_19_156-9_093

Page: cote 156-9, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 14:14:31 UTC.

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
| a letter | 3 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:10:02 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=20
2026-12-03 14:11:11 UTC  CROP  P01 P01_c01.jpg scan_box=990,145,1369,258 size=700x209
2026-12-03 14:11:12 UTC  CROP  P02 P02_c01.jpg scan_box=798,526,1143,678 size=700x308
2026-12-03 14:11:12 UTC  CROP  P03 P03_c01.jpg scan_box=776,767,981,880 size=700x386
2026-12-03 14:11:13 UTC  CROP  P04 P04_c01.jpg scan_box=1422,756,1640,882 size=700x405
2026-12-03 14:11:13 UTC  CROP  P06 P06_c01.jpg scan_box=834,1063,1151,1180 size=700x258
2026-12-03 14:11:13 UTC  CROP  P07 P07_c01.jpg scan_box=1301,1159,1453,1300 size=700x649
2026-12-03 14:11:14 UTC  CROP  P08 P08_c01.jpg scan_box=608,1377,875,1472 size=700x249
2026-12-03 14:11:14 UTC  CROP  P08 P08_c02.jpg scan_box=1010,1431,1282,1517 size=700x221
2026-12-03 14:11:15 UTC  CROP  P09 P09_c01.jpg scan_box=1193,1476,1503,1552 size=700x172
2026-12-03 14:11:15 UTC  CROP  P12 P12_c01.jpg scan_box=1163,1734,1507,1828 size=700x191
2026-12-03 14:11:15 UTC  CROP  P13 P13_c01.jpg scan_box=567,1866,680,1930 size=700x396
2026-12-03 14:11:16 UTC  CROP  P15 P15_c01.jpg scan_box=331,1925,514,1982 size=700x218
2026-12-03 14:11:16 UTC  CROP  P17 P17_c01.jpg scan_box=809,1982,1085,2099 size=700x297
2026-12-03 14:11:17 UTC  CROP  P17 P17_c02.jpg scan_box=1256,1952,1555,2082 size=700x304
2026-12-03 14:11:17 UTC  CROP  P19 P19_c01.jpg scan_box=586,2271,890,2337 size=700x152
2026-12-03 14:12:10 UTC  READINGS  places=13 letters=25 seen_sha256=95527e0485f21f571e701e0ca4dcd4d8d640ecb34382c8d41ad6f00072089244
2026-12-03 14:14:31 UTC  APPLY  places=13 changed=9 page_sha256=c96ba75e3773d0cce138432ac21301dca2c28c6af751f64f4f9d6605dbfb9dbc answers_sha256=04f27752ed1819afb0515bbee5a3b2dd8321a1380ef3f43dd6211ea7d7ef5019 unknown_commands=0
2026-12-03 14:14:31 UTC  DONE  all conditions hold
```
