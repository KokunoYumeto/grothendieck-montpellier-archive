# How the run worked: Q156x8_25_156-8_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_25_156-8_125

Page: cote 156-8, scan 125. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:07 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=22
2026-12-03 15:19:00 UTC  CROP  P01 P01_c01.jpg scan_box=318,108,406,159 size=700x406
2026-12-03 15:19:01 UTC  CROP  P03 P03_c01.jpg scan_box=472,620,637,743 size=700x522
2026-12-03 15:19:01 UTC  CROP  P04 P04_c01.jpg scan_box=926,618,1208,751 size=700x330
2026-12-03 15:19:01 UTC  CROP  P05 P05_c01.jpg scan_box=1235,719,1486,812 size=700x259
2026-12-03 15:19:01 UTC  CROP  P06 P06_c01.jpg scan_box=642,870,870,948 size=700x239
2026-12-03 15:19:01 UTC  CROP  P07 P07_c01.jpg scan_box=615,1063,1026,1232 size=700x288
2026-12-03 15:19:01 UTC  CROP  P08 P08_c01.jpg scan_box=765,1195,1258,1280 size=700x121
2026-12-03 15:19:02 UTC  CROP  P09 P09_c01.jpg scan_box=1211,1292,1449,1375 size=700x244
2026-12-03 15:19:02 UTC  CROP  P10 P10_c01.jpg scan_box=790,1443,1136,1524 size=700x164
2026-12-03 15:19:02 UTC  CROP  P11 P11_c01.jpg scan_box=932,1590,1331,1660 size=700x123
2026-12-03 15:19:02 UTC  CROP  P13 P13_c01.jpg scan_box=837,1672,976,1773 size=700x509
2026-12-03 15:19:02 UTC  CROP  P14 P14_c01.jpg scan_box=1010,1698,1193,1763 size=700x249
2026-12-03 15:19:03 UTC  CROP  P16 P16_c01.jpg scan_box=264,1984,580,2114 size=700x288 on=G05
2026-12-03 15:19:03 UTC  CROP  P19 P19_c01.jpg scan_box=1272,1963,1590,2026 size=700x139
2026-12-03 15:19:03 UTC  CROP  P20 P20_c01.jpg scan_box=648,2096,738,2143 size=700x366
2026-12-03 15:19:03 UTC  CROP  P22 P22_c01.jpg scan_box=926,2130,1557,2239 size=700x121
2026-12-03 15:19:04 UTC  CROP  P23 P23_c01.jpg scan_box=1231,1784,1669,1929 size=700x232 on=G05
2026-12-03 15:19:35 UTC  CROP  P23 P23_c02.jpg scan_box=1588,1792,1665,1849 size=700x518 on=G05
2026-12-03 15:19:35 UTC  CROP  P22 P22_c02.jpg scan_box=306,2170,408,2253 size=700x570 on=G05
2026-12-03 15:20:34 UTC  READINGS  places=17 letters=30 seen_sha256=7a610c7fc9a78c538e374d729a02fe0dfeb6e5f2d3b883ec16ffc332bebe4667
2026-12-03 15:24:10 UTC  APPLY  places=17 changed=9 page_sha256=5d7b1a076f36900bf07be3ce93806b0522331489efe9c89e569635db79880352 answers_sha256=d06d3c11c6d650dad480bcb9bf9d052557e3a13d825080bab24cf375364477f8 unknown_commands=0
2026-12-03 15:24:10 UTC  DONE  all conditions hold
```
