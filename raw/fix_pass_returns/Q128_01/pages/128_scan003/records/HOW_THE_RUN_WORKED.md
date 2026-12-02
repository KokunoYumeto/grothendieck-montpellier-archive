# How the run worked: Q128_01_128_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_01_128_003

Page: cote 128, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:25 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-02 12:53:11 UTC  CROP  P01 P01_c01.jpg scan_box=681,179,1187,303 size=700x172
2026-12-02 12:53:11 UTC  CROP  P02 P02_c01.jpg scan_box=968,477,1331,579 size=700x197
2026-12-02 12:53:11 UTC  CROP  P03 P03_c01.jpg scan_box=541,554,941,653 size=700x173
2026-12-02 12:53:11 UTC  CROP  P05 P05_c01.jpg scan_box=1382,529,1600,658 size=700x414
2026-12-02 12:53:12 UTC  CROP  P08 P08_c01.jpg scan_box=303,764,472,847 size=700x344
2026-12-02 12:53:12 UTC  CROP  P09 P09_c01.jpg scan_box=1486,732,1670,831 size=700x377 on=G02
2026-12-02 12:53:12 UTC  CROP  P10 P10_c01.jpg scan_box=526,878,696,955 size=700x317
2026-12-02 12:53:13 UTC  CROP  P11 P11_c01.jpg scan_box=1323,957,1514,1053 size=700x352
2026-12-02 12:53:13 UTC  CROP  P12 P12_c01.jpg scan_box=344,1126,820,1208 size=700x121
2026-12-02 12:53:13 UTC  CROP  P13 P13_c01.jpg scan_box=1409,1114,1674,1192 size=700x206
2026-12-02 12:53:13 UTC  CROP  P14 P14_c01.jpg scan_box=764,1247,955,1522 size=486x700
2026-12-02 12:53:13 UTC  CROP  P14 P14_c02.jpg scan_box=1053,1238,1267,1518 size=535x700
2026-12-02 12:53:14 UTC  CROP  P15 P15_c01.jpg scan_box=894,1789,1171,1893 size=700x263
2026-12-02 12:53:14 UTC  CROP  P16 P16_c01.jpg scan_box=810,1913,965,1991 size=700x352
2026-12-02 12:53:14 UTC  CROP  P18 P18_c01.jpg scan_box=832,2063,1267,2140 size=700x124
2026-12-02 12:54:57 UTC  CROP  P14 P14_c03.jpg scan_box=1070,1419,1126,1465 size=700x575
2026-12-02 12:54:57 UTC  CROP  P08 P08_c02.jpg scan_box=1406,654,1672,738 size=700x221
2026-12-02 12:55:48 UTC  READINGS  places=14 letters=28 seen_sha256=6b93b5b0c78b72d93070bbb8b0f9d06c39ee51040d6f16aaadf335e5b585db42
2026-12-02 12:57:18 UTC  CROP  P08 P08_c03.jpg scan_box=301,645,624,747 size=700x221
2026-12-02 12:58:55 UTC  APPLY  places=14 changed=8 page_sha256=d6e2e39c1e8a42ddb70fdbc25614dbfed03f0668ba645baa43d7c16d4ec722c0 answers_sha256=ac36460cc72d6a0b485aa594b26969253c5001d2ed7d2a4468371134849c57ff unknown_commands=0
2026-12-02 12:58:55 UTC  DONE  all conditions hold
2026-12-02 13:25:15 UTC  APPLY  places=14 changed=8 page_sha256=cdb45615473d41f892c4d32f260500b68ef35f4ab2fc56f04332391cc43a0326 answers_sha256=cf62ff81e1f6e431e69b8fe4b1f64c17fbb5ebd95567254c45cb891aec66d75c unknown_commands=0
2026-12-02 13:25:15 UTC  DONE  all conditions hold
2026-12-02 13:28:26 UTC  DONE  all conditions hold
```
