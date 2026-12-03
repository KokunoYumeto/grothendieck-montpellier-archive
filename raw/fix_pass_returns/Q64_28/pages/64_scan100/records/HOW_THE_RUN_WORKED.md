# How the run worked: Q64_28_64_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_28_64_100

Page: cote 64, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:16 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=22
2026-12-03 15:50:26 UTC  CROP  P04 P04_c01.jpg scan_box=404,363,511,491 size=585x700
2026-12-03 15:50:27 UTC  CROP  P05 P05_c01.jpg scan_box=1076,337,1209,429 size=700x484
2026-12-03 15:50:27 UTC  CROP  P06 P06_c01.jpg scan_box=269,476,512,560 size=700x242
2026-12-03 15:50:27 UTC  CROP  P11 P11_c01.jpg scan_box=1162,807,1539,915 size=700x201
2026-12-03 15:50:28 UTC  CROP  P13 P13_c01.jpg scan_box=921,1061,1647,1191 size=700x125
2026-12-03 15:50:28 UTC  CROP  P13 P13_c02.jpg scan_box=272,1174,1348,1358 size=700x120
2026-12-03 15:50:28 UTC  CROP  P14 P14_c01.jpg scan_box=259,1348,899,1479 size=700x143
2026-12-03 15:50:29 UTC  CROP  P15 P15_c01.jpg scan_box=546,1435,1000,1568 size=700x205
2026-12-03 15:50:29 UTC  CROP  P15 P15_c02.jpg scan_box=1203,1373,1578,1494 size=700x226
2026-12-03 15:50:29 UTC  CROP  P17 P17_c01.jpg scan_box=991,1521,1166,1629 size=700x432
2026-12-03 15:50:29 UTC  CROP  P19 P19_c01.jpg scan_box=804,1729,1067,1858 size=700x343
2026-12-03 15:50:30 UTC  CROP  P20 P20_c01.jpg scan_box=1258,1719,1535,1818 size=700x250
2026-12-03 15:53:02 UTC  CROP  P05 P05_c02.jpg scan_box=826,331,1227,443 size=700x196
2026-12-03 15:54:05 UTC  READINGS  places=10 letters=20 seen_sha256=f5fd9b5c897e3004dae7740e0acd8ec5137fb6222704d981c4a853726f0c155d
2026-12-03 15:58:06 UTC  APPLY  places=10 changed=4 page_sha256=f99ab23016ee412f32b67a64c89dc0e66f50b9e7000cc90fbe4fb5d6da43fd11 answers_sha256=743ec30de9f39aa947bbb164cfadbb34b7347568625bfe55b00c114a63dddd9f unknown_commands=0
2026-12-03 15:58:06 UTC  DONE  all conditions hold
2026-12-03 16:08:00 UTC  DONE  all conditions hold
```
