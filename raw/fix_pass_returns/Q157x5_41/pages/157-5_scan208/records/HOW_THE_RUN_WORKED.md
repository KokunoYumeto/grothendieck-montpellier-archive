# How the run worked: Q157x5_41_157-5_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_41_157-5_208

Page: cote 157-5, scan 208. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:56 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=20
2026-12-03 15:45:24 UTC  CROP  P01 P01_c01.jpg scan_box=270,94,395,174 size=700x448
2026-12-03 15:45:25 UTC  CROP  P02 P02_c01.jpg scan_box=940,88,1041,154 size=700x457
2026-12-03 15:45:25 UTC  CROP  P06 P06_c01.jpg scan_box=1428,674,1676,954 size=620x700 on=page.jpg
2026-12-03 15:45:25 UTC  CROP  P06 P06_c02.jpg scan_box=1242,742,1641,862 size=700x211
2026-12-03 15:45:26 UTC  CROP  P09 P09_c01.jpg scan_box=910,1147,1294,1255 size=700x197
2026-12-03 15:45:26 UTC  CROP  P10 P10_c01.jpg scan_box=899,1268,1089,1376 size=700x398
2026-12-03 15:45:26 UTC  CROP  P11 P11_c01.jpg scan_box=301,1430,395,1516 size=700x640
2026-12-03 15:45:27 UTC  CROP  P12 P12_c01.jpg scan_box=735,1428,838,1507 size=700x537
2026-12-03 15:45:27 UTC  CROP  P16 P16_c01.jpg scan_box=853,1829,1084,1951 size=700x370
2026-12-03 15:45:27 UTC  CROP  P16 P16_c02.jpg scan_box=1137,1806,1459,1920 size=700x248
2026-12-03 15:45:28 UTC  CROP  P16 P16_c03.jpg scan_box=1462,1842,1635,1936 size=700x380 on=M01
2026-12-03 15:45:28 UTC  CROP  P17 P17_c01.jpg scan_box=315,2048,826,2158 size=700x151
2026-12-03 15:45:29 UTC  CROP  P18 P18_c01.jpg scan_box=735,2037,1278,2126 size=700x115
2026-12-03 15:45:30 UTC  CROP  P19 P19_c01.jpg scan_box=778,2158,1099,2261 size=700x225
2026-12-03 15:45:30 UTC  CROP  P20 P20_c01.jpg scan_box=948,2227,1259,2322 size=700x214
2026-12-03 15:45:30 UTC  CROP  X01 X01_c01.jpg scan_box=696,1513,817,1608 size=700x550 on=G04
2026-12-03 15:47:50 UTC  CROP  X02 X02_c01.jpg scan_box=1425,1995,1564,2099 size=700x524 on=M01
2026-12-03 15:48:12 UTC  READINGS  places=12 letters=12 seen_sha256=634868427339441bfeff0fbb4e5600b189104afbf96f6a2e5f475e8481c5c4aa
2026-12-03 15:50:27 UTC  APPLY  places=12 changed=13 page_sha256=21d64941b92dac903a8f2a8d6a7958ffb713a18be4ec122728371ac24346489d answers_sha256=3b98723b7342146c05902f9752bd94e739fd34992abc440140ed22d6804e9147 unknown_commands=0
2026-12-03 15:50:27 UTC  DONE  all conditions hold
2026-12-03 16:00:44 UTC  DONE  all conditions hold
```
