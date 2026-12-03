# How the run worked: Q156x8_19_156-8_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_19_156-8_097

Page: cote 156-8, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 14:23:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:18:51 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=19
2026-12-03 14:19:41 UTC  CROP  P02 P02_c01.jpg scan_box=1316,115,1488,222 size=700x435
2026-12-03 14:19:41 UTC  CROP  P03 P03_c01.jpg scan_box=481,231,702,304 size=700x231
2026-12-03 14:19:41 UTC  CROP  P03 P03_c02.jpg scan_box=685,233,853,349 size=700x483
2026-12-03 14:19:41 UTC  CROP  P04 P04_c01.jpg scan_box=341,334,639,411 size=700x181
2026-12-03 14:19:41 UTC  CROP  P05 P05_c01.jpg scan_box=1354,333,1642,435 size=700x248
2026-12-03 14:19:41 UTC  CROP  P06 P06_c01.jpg scan_box=971,565,1522,681 size=700x147
2026-12-03 14:19:42 UTC  CROP  P07 P07_c01.jpg scan_box=1337,799,1566,872 size=700x223
2026-12-03 14:19:42 UTC  CROP  P08 P08_c01.jpg scan_box=679,855,1076,947 size=700x162
2026-12-03 14:19:42 UTC  CROP  P09 P09_c01.jpg scan_box=525,963,836,1024 size=700x137
2026-12-03 14:19:42 UTC  CROP  P10 P10_c01.jpg scan_box=1341,990,1512,1056 size=700x270
2026-12-03 14:19:42 UTC  CROP  P11 P11_c01.jpg scan_box=543,1191,767,1255 size=700x200
2026-12-03 14:19:42 UTC  CROP  P12 P12_c01.jpg scan_box=807,1178,858,1235 size=626x700
2026-12-03 14:19:43 UTC  CROP  P13 P13_c01.jpg scan_box=500,1261,820,1368 size=700x234
2026-12-03 14:19:43 UTC  CROP  P18 P18_c01.jpg scan_box=574,1940,983,2034 size=700x161
2026-12-03 14:19:43 UTC  CROP  P18 P18_c02.jpg scan_box=966,1920,1639,2027 size=700x111
2026-12-03 14:19:43 UTC  CROP  P19 P19_c01.jpg scan_box=544,2004,717,2115 size=700x449
2026-12-03 14:19:43 UTC  CROP  P20 P20_c01.jpg scan_box=29,300,273,676 size=454x700 on=G02
2026-12-03 14:19:43 UTC  CROP  P21 P21_c01.jpg scan_box=32,385,250,685 size=509x700 on=G02
2026-12-03 14:20:28 UTC  READINGS  places=16 letters=29 seen_sha256=b4c54e46de080ffcf76727c4ed3951fdd3f861aba1ca69a43d45a514515ee165
2026-12-03 14:22:21 UTC  CROP  X01 X01_c01.jpg scan_box=820,1374,1024,1478 size=700x357 on=G04
2026-12-03 14:23:46 UTC  APPLY  places=16 changed=8 page_sha256=c54f090a76d939b9c13c77d3f1d7627ed9415bbb293b3791e5ccd57c2d9facdf answers_sha256=d25dbcc748964845ca6b216b161218f5b84ed37de14ec7163519a4b9a1093b75 unknown_commands=0
2026-12-03 14:23:46 UTC  DONE  all conditions hold
```
