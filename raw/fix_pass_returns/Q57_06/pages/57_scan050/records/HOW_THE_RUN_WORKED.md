# How the run worked: Q57_06_57_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_06_57_050

Page: cote 57, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 14:18:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:41 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=22
2026-12-03 14:15:03 UTC  CROP  P02 P02_c01.jpg scan_box=723,61,918,173 size=700x402
2026-12-03 14:15:04 UTC  CROP  P03 P03_c01.jpg scan_box=694,193,811,273 size=700x479
2026-12-03 14:15:04 UTC  CROP  P04 P04_c01.jpg scan_box=848,202,1117,284 size=700x213
2026-12-03 14:15:04 UTC  CROP  P05 P05_c01.jpg scan_box=602,287,709,379 size=700x602
2026-12-03 14:15:04 UTC  CROP  P06 P06_c01.jpg scan_box=1349,324,1441,390 size=700x502
2026-12-03 14:15:04 UTC  CROP  P08 P08_c01.jpg scan_box=380,494,457,574 size=674x700
2026-12-03 14:15:04 UTC  CROP  P10 P10_c01.jpg scan_box=717,472,835,561 size=700x528
2026-12-03 14:15:05 UTC  CROP  P12 P12_c01.jpg scan_box=731,567,1325,665 size=700x115
2026-12-03 14:15:05 UTC  CROP  P13 P13_c01.jpg scan_box=417,663,734,739 size=700x168
2026-12-03 14:15:05 UTC  CROP  P14 P14_c01.jpg scan_box=821,718,1068,812 size=700x266
2026-12-03 14:15:05 UTC  CROP  P15 P15_c01.jpg scan_box=1279,738,1402,813 size=700x427
2026-12-03 14:15:05 UTC  CROP  P16 P16_c01.jpg scan_box=696,802,912,865 size=700x204
2026-12-03 14:15:05 UTC  CROP  P16 P16_c02.jpg scan_box=937,796,1173,867 size=700x211
2026-12-03 14:15:06 UTC  CROP  P18 P18_c01.jpg scan_box=775,1164,1034,1247 size=700x224
2026-12-03 14:15:06 UTC  CROP  P19 P19_c01.jpg scan_box=1402,1236,1643,1308 size=700x209
2026-12-03 14:15:06 UTC  CROP  P20 P20_c01.jpg scan_box=668,1368,766,1444 size=700x543
2026-12-03 14:16:11 UTC  READINGS  places=15 letters=29 seen_sha256=b4bde8a2bce776571f044014ec2eed744ff3f3ff143c6c01b8f3d0af85570d76
2026-12-03 14:17:24 UTC  CROP  X01 X01_c01.jpg scan_box=445,1449,766,1543 size=700x205 on=G04
2026-12-03 14:18:18 UTC  APPLY  places=15 changed=7 page_sha256=fd0ba1321e608c7530c6da4b7f1be4f5e2cc31340886f522c4e0b41c7df2e4d6 answers_sha256=31f6639c5a3a1657f92ff6848ae4543245c0a853244f20775b7fc34871ea8d59 unknown_commands=0
2026-12-03 14:18:18 UTC  DONE  all conditions hold
```
