# How the run worked: Q101_04_101_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_04_101_026

Page: cote 101, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:30 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=19
2026-12-02 11:56:36 UTC  CROP  P01 P01_c01.jpg scan_box=898,82,1161,192 size=700x293
2026-12-02 11:56:36 UTC  CROP  P05 P05_c01.jpg scan_box=638,749,812,815 size=700x266
2026-12-02 11:56:36 UTC  CROP  P07 P07_c01.jpg scan_box=758,900,1185,1000 size=700x164
2026-12-02 11:56:36 UTC  CROP  P07 P07_c02.jpg scan_box=1181,893,1623,990 size=700x154
2026-12-02 11:56:37 UTC  CROP  P10 P10_c01.jpg scan_box=399,1118,651,1208 size=700x250
2026-12-02 11:56:37 UTC  CROP  P11 P11_c01.jpg scan_box=784,1070,1207,1194 size=700x205
2026-12-02 11:56:37 UTC  CROP  P12 P12_c01.jpg scan_box=581,1230,965,1303 size=700x133
2026-12-02 11:56:37 UTC  CROP  P13 P13_c01.jpg scan_box=403,1339,692,1446 size=700x259
2026-12-02 11:56:37 UTC  CROP  P13 P13_c02.jpg scan_box=877,1320,1131,1515 size=700x537
2026-12-02 11:56:37 UTC  CROP  P13 P13_c03.jpg scan_box=1224,1289,1591,1401 size=700x214
2026-12-02 11:56:38 UTC  CROP  P15 P15_c01.jpg scan_box=1263,1525,1709,1592 size=700x105
2026-12-02 11:56:38 UTC  CROP  P19 P19_c01.jpg scan_box=1415,2024,1609,2142 size=700x426
2026-12-02 11:58:09 UTC  READINGS  places=12 letters=24 seen_sha256=6ad62db6b1b33f691d703674ea98d3281c03c3b83d27c1212aea6647ca19f29e
2026-12-02 12:00:08 UTC  CROP  P11 P11_c02.jpg scan_box=991,1085,1168,1119 size=700x134
2026-12-02 12:00:08 UTC  CROP  P19 P19_c02.jpg scan_box=1456,2031,1535,2129 size=564x700
2026-12-02 12:01:54 UTC  APPLY  places=12 changed=3 page_sha256=59d10fdfe54f79ef0f3920d16e1e8bad5c1463d357a54e4ee88e8c7666d69daf answers_sha256=f0dc5d765a47a5b2c72ccda4f768a3ff6c86bba9a2d97b25b2a8aff3d7ccec3d unknown_commands=0
2026-12-02 12:01:54 UTC  DONE  all conditions hold
2026-12-02 12:03:47 UTC  APPLY  places=12 changed=3 page_sha256=59d10fdfe54f79ef0f3920d16e1e8bad5c1463d357a54e4ee88e8c7666d69daf answers_sha256=6d1667be32627d9583959625a90cdc815b51c8277741ea7bb50425079f212978 unknown_commands=0
2026-12-02 12:03:47 UTC  DONE  all conditions hold
2026-12-02 12:05:49 UTC  DONE  all conditions hold
```
