# How the run worked: Q157x5_51_157-5_257

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_51_157-5_257

Page: cote 157-5, scan 257. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:45 UTC  PLACES  places=11 pictures=8 his=0 placed_by_map=20
2026-12-03 15:46:12 UTC  CROP  P01 P01_c01.jpg scan_box=518,177,771,243 size=700x183
2026-12-03 15:46:13 UTC  CROP  P04 P04_c01.jpg scan_box=742,547,1028,665 size=700x289
2026-12-03 15:46:13 UTC  CROP  P09 P09_c01.jpg scan_box=242,1017,1364,1247 size=700x143
2026-12-03 15:46:13 UTC  CROP  P10 P10_c01.jpg scan_box=581,1228,731,1311 size=700x387
2026-12-03 15:46:14 UTC  CROP  P12 P12_c01.jpg scan_box=754,1307,1211,1491 size=700x282
2026-12-03 15:46:14 UTC  CROP  P12 P12_c02.jpg scan_box=1227,1268,1665,1434 size=700x265
2026-12-03 15:46:14 UTC  CROP  P14 P14_c01.jpg scan_box=256,1639,358,1706 size=700x460
2026-12-03 15:46:14 UTC  CROP  P16 P16_c01.jpg scan_box=811,1615,1075,1693 size=700x207
2026-12-03 15:46:15 UTC  CROP  P17 P17_c01.jpg scan_box=1484,1614,1622,1682 size=700x345
2026-12-03 15:46:15 UTC  CROP  P18 P18_c01.jpg scan_box=1013,1696,1119,1784 size=700x581 on=G05
2026-12-03 15:46:15 UTC  CROP  P20 P20_c01.jpg scan_box=715,1869,1304,2010 size=700x168
2026-12-03 15:46:16 UTC  CROP  P20 P20_c02.jpg scan_box=1251,2065,1650,2205 size=700x246
2026-12-03 15:47:25 UTC  CROP  P21 P21_c01.jpg scan_box=79,358,705,722 size=700x407 on=page.jpg
2026-12-03 15:47:26 UTC  CROP  X01 X01_c01.jpg scan_box=1306,1706,1393,1790 size=700x676 on=G05
2026-12-03 15:49:39 UTC  READINGS  places=11 letters=11 seen_sha256=cbed548fbb72105a75ea3e99af3624db671f4837b8919251977b7494a73b5b5e
2026-12-03 15:52:38 UTC  APPLY  places=11 changed=5 page_sha256=5a59c11158caada6fe996bd9bae1c91804a5872f3d28af81c2c355f0818b3312 answers_sha256=4fbd4a5d0683d6da31cc7896973500fb726b313234d0c283521d7579fa57ab5c unknown_commands=0
2026-12-03 15:52:38 UTC  DONE  all conditions hold
```
