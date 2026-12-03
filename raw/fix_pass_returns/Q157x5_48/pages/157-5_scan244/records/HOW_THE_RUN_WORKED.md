# How the run worked: Q157x5_48_157-5_244

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_48_157-5_244

Page: cote 157-5, scan 244. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:53 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=13
2026-12-03 15:52:28 UTC  CROP  P01 P01_c01.jpg scan_box=1143,42,1257,112 size=700x430
2026-12-03 15:52:29 UTC  CROP  P03 P03_c01.jpg scan_box=402,215,544,301 size=700x424
2026-12-03 15:52:29 UTC  CROP  P04 P04_c01.jpg scan_box=1410,198,1642,305 size=700x323
2026-12-03 15:52:29 UTC  CROP  P05 P05_c01.jpg scan_box=1548,645,1671,760 size=700x654
2026-12-03 15:52:30 UTC  CROP  P06 P06_c01.jpg scan_box=795,877,1016,990 size=700x358
2026-12-03 15:52:30 UTC  CROP  P07 P07_c01.jpg scan_box=1254,968,1573,1085 size=700x257
2026-12-03 15:52:30 UTC  CROP  P07 P07_c02.jpg scan_box=245,1081,662,1228 size=700x247
2026-12-03 15:52:31 UTC  CROP  P08 P08_c01.jpg scan_box=708,1046,1175,1202 size=700x234
2026-12-03 15:52:31 UTC  CROP  P10 P10_c01.jpg scan_box=617,1505,1045,1624 size=700x195
2026-12-03 15:52:31 UTC  CROP  P11 P11_c01.jpg scan_box=1151,1562,1331,1689 size=700x494
2026-12-03 15:52:31 UTC  CROP  P12 P12_c01.jpg scan_box=524,1702,1159,1820 size=700x130
2026-12-03 15:52:32 UTC  CROP  P13 P13_c01.jpg scan_box=1348,2198,1637,2330 size=700x320
2026-12-03 15:55:37 UTC  READINGS  places=11 letters=11 seen_sha256=105f5faac93330c6072a32e58bff78fc825e6428925c70200a73503918a09fb4
2026-12-03 15:58:35 UTC  CROP  P13 P13_c02.jpg scan_box=159,2253,295,2345 size=700x474 on=page.jpg
2026-12-03 15:58:36 UTC  CROP  X01 X01_c01.jpg scan_box=990,1186,1247,1307 size=700x330 on=G02
2026-12-03 15:58:36 UTC  CROP  X02 X02_c01.jpg scan_box=536,917,630,1000 size=700x618 on=G02
2026-12-03 16:06:00 UTC  APPLY  places=11 changed=11 page_sha256=14671adbee63454ecb6914f635ca132f15a6e6f1578593ebaeb81189e4f7cc07 answers_sha256=c73a70c5144bd9cfc792415b576953d1307f1e20ed59728b4f6ec8381e79bd4d unknown_commands=0
2026-12-03 16:06:00 UTC  DONE  all conditions hold
2026-12-03 16:06:58 UTC  DONE  all conditions hold
```
