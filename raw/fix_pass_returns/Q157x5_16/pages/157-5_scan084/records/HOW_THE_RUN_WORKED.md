# How the run worked: Q157x5_16_157-5_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_16_157-5_084

Page: cote 157-5, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: P01 (none (G01 x0.50)), P05 (none (G01 x0.50)).

## The log

```
2026-12-03 16:02:48 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=11
2026-12-03 16:04:23 UTC  CROP  P02 P02_c01.jpg scan_box=262,763,591,888 size=700x266
2026-12-03 16:04:23 UTC  CROP  P03 P03_c01.jpg scan_box=648,735,791,842 size=700x524
2026-12-03 16:04:23 UTC  CROP  P06 P06_c01.jpg scan_box=194,1118,955,1599 size=700x442
2026-12-03 16:04:24 UTC  CROP  P06 P06_c02.jpg scan_box=794,1182,1646,1479 size=700x244
2026-12-03 16:04:24 UTC  CROP  P07 P07_c01.jpg scan_box=580,1502,1181,1677 size=700x204
2026-12-03 16:04:24 UTC  CROP  P08 P08_c01.jpg scan_box=1515,1535,1664,1655 size=700x564
2026-12-03 16:04:24 UTC  CROP  P09 P09_c01.jpg scan_box=1371,1805,1494,1905 size=700x569
2026-12-03 16:04:25 UTC  CROP  P11 P11_c01.jpg scan_box=1378,2094,1482,2202 size=674x700
2026-12-03 16:04:25 UTC  CROP  P12 P12_c01.jpg scan_box=8,583,481,1208 size=530x700 on=G01
2026-12-03 16:06:46 UTC  CROP  P06 P06_c03.jpg scan_box=528,1202,1155,1427 size=700x251
2026-12-03 16:06:47 UTC  CROP  P12 P12_c02.jpg scan_box=198,625,477,918 size=667x700 on=G01
2026-12-03 16:07:36 UTC  CROP  P07 P07_c02.jpg scan_box=368,1599,475,1662 size=700x412 on=G02
2026-12-03 16:08:07 UTC  READINGS  places=10 letters=10 seen_sha256=b5d2b8691f6b16edfd21f57aafa37c953da8ccae340d1ceb109c23e0a1967c48
2026-12-03 16:10:47 UTC  CROP  X01 X01_c01.jpg scan_box=283,1850,446,1935 size=700x365 on=G02
2026-12-03 16:14:11 UTC  APPLY  places=10 changed=7 page_sha256=63df71c3800d087b5c3c2e108a21fd783de73f69a2668a4b39390353ccd9470d answers_sha256=8c6aa2d753a43dca82fa24654335654ccb230cd9362e17effe3218f347ac6430 unknown_commands=0
2026-12-03 16:14:11 UTC  DONE  all conditions hold
2026-12-03 16:29:42 UTC  DONE  all conditions hold
```
