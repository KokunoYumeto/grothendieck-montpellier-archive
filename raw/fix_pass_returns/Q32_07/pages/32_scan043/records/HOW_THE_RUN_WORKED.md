# How the run worked: Q32_07_32_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_07_32_043

Page: cote 32, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:37:20 UTC  PLACES  places=9 pictures=3 his=3 placed_by_map=20
2026-12-03 20:37:48 UTC  CROP  P03 P03_c01.jpg scan_box=1152,69,1369,155 size=700x277
2026-12-03 20:37:48 UTC  CROP  P05 P05_c01.jpg scan_box=470,201,627,322 size=700x539
2026-12-03 20:37:48 UTC  CROP  P13 P13_c01.jpg scan_box=635,575,794,644 size=700x304
2026-12-03 20:37:48 UTC  CROP  P13 P13_c02.jpg scan_box=727,625,883,707 size=700x368
2026-12-03 20:37:48 UTC  CROP  P13 P13_c03.jpg scan_box=870,619,1023,704 size=700x389
2026-12-03 20:37:48 UTC  CROP  P13 P13_c04.jpg scan_box=1006,624,1212,708 size=700x285
2026-12-03 20:37:48 UTC  CROP  P15 P15_c01.jpg scan_box=480,785,608,890 size=700x574
2026-12-03 20:37:48 UTC  CROP  P18 P18_c01.jpg scan_box=1087,1017,1199,1087 size=700x438
2026-12-03 20:37:48 UTC  CROP  P18 P18_c02.jpg scan_box=1199,1019,1321,1088 size=700x396
2026-12-03 20:37:48 UTC  CROP  P19 P19_c01.jpg scan_box=1314,1034,1435,1096 size=700x359
2026-12-03 20:37:48 UTC  CROP  P21 P21_c01.jpg scan_box=11,128,342,369 size=700x510 on=G01
2026-12-03 20:37:48 UTC  CROP  P01 P01_c01.jpg scan_box=1481,75,1627,145 size=700x336
2026-12-03 20:38:07 UTC  READINGS  places=9 letters=18 seen_sha256=2e898eb5e5ef72d8198e598d8c750dcb72df14fa7bf54808548f43e4b4a1170d
2026-12-03 20:38:13 UTC  CROP  X01 X01_c01.jpg scan_box=1534,82,1617,138 size=700x472 on=G01
2026-12-03 20:38:48 UTC  APPLY  places=9 changed=3 page_sha256=b2394bf215809ad00b337bb283d1faf6bfbf029c9f5358e1bc27258099cda17c answers_sha256=7d70a5e5c187b4d23e80f2b6ad7b7ba36c10e27821458eff1cc07f065325709a unknown_commands=0
2026-12-03 20:38:48 UTC  DONE  all conditions hold
2026-12-03 20:44:46 UTC  DONE  all conditions hold
```
