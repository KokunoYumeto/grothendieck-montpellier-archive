# How the run worked: Q156x8_25_156-8_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_25_156-8_126

Page: cote 156-8, scan 126. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:10 UTC.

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
| a letter | 3 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:11 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 15:25:01 UTC  CROP  P02 P02_c01.jpg scan_box=1393,91,1660,185 size=700x246
2026-12-03 15:25:01 UTC  CROP  P03 P03_c01.jpg scan_box=790,205,1076,374 size=700x414
2026-12-03 15:25:01 UTC  CROP  P03 P03_c02.jpg scan_box=1048,271,1436,470 size=700x359
2026-12-03 15:25:02 UTC  CROP  P05 P05_c01.jpg scan_box=1201,562,1347,651 size=700x427
2026-12-03 15:25:02 UTC  CROP  P06 P06_c01.jpg scan_box=1349,547,1586,680 size=700x393
2026-12-03 15:25:02 UTC  CROP  P07 P07_c01.jpg scan_box=465,982,1094,1100 size=700x131
2026-12-03 15:25:03 UTC  CROP  P08 P08_c01.jpg scan_box=453,1118,743,1292 size=700x420
2026-12-03 15:25:03 UTC  CROP  P09 P09_c01.jpg scan_box=876,1121,1419,1232 size=700x143
2026-12-03 15:25:03 UTC  CROP  P10 P10_c01.jpg scan_box=943,1336,1324,1426 size=700x165
2026-12-03 15:25:04 UTC  CROP  P11 P11_c01.jpg scan_box=657,1470,1054,1610 size=700x247
2026-12-03 15:25:04 UTC  CROP  P11 P11_c02.jpg scan_box=1055,1463,1463,1602 size=700x238
2026-12-03 15:25:04 UTC  CROP  P12 P12_c01.jpg scan_box=582,1614,655,1683 size=700x662
2026-12-03 15:25:04 UTC  CROP  P13 P13_c01.jpg scan_box=752,1735,1010,1848 size=700x307
2026-12-03 15:25:05 UTC  CROP  P14 P14_c01.jpg scan_box=960,2099,1237,2190 size=700x230
2026-12-03 15:25:51 UTC  CROP  P07 P07_c02.jpg scan_box=252,687,734,884 size=700x286
2026-12-03 15:25:51 UTC  CROP  P08 P08_c02.jpg scan_box=475,997,788,1099 size=700x228
2026-12-03 15:25:51 UTC  CROP  P10 P10_c02.jpg scan_box=646,1319,1019,1420 size=700x190 on=G03
2026-12-03 15:26:44 UTC  READINGS  places=12 letters=23 seen_sha256=169ddd63ff03d75eb2d0869700ded53874d4a13bc5a9f0a8dcfbe025cd6244e6
2026-12-03 15:29:10 UTC  APPLY  places=12 changed=9 page_sha256=4e901fe39e44ae80678156ae285869a57604e2bc010034f6514640ab58fc4338 answers_sha256=79e4b0aa6a85b910b36c2b1a06d0a32fbe4e18372f6189b218096bf2043227aa unknown_commands=0
2026-12-03 15:29:10 UTC  DONE  all conditions hold
```
