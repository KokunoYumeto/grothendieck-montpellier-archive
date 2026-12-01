# How the run worked: FIXA76_77_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA76_77_018

Page: cote 77, scan 18. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:13:15 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=12
2026-12-01 15:13:44 UTC  CROP  P03 P03_c01.jpg scan_box=959,135,1031,255 size=420x700
2026-12-01 15:13:44 UTC  CROP  P04 P04_c01.jpg scan_box=281,253,414,316 size=700x332
2026-12-01 15:13:44 UTC  CROP  P05 P05_c01.jpg scan_box=267,353,566,421 size=700x159
2026-12-01 15:13:44 UTC  CROP  P06 P06_c01.jpg scan_box=742,350,818,420 size=700x645
2026-12-01 15:13:44 UTC  CROP  P07 P07_c01.jpg scan_box=899,310,1264,411 size=700x194
2026-12-01 15:13:44 UTC  CROP  P07 P07_c02.jpg scan_box=1240,321,1623,447 size=700x230
2026-12-01 15:13:44 UTC  CROP  P07 P07_c03.jpg scan_box=308,412,726,482 size=700x117
2026-12-01 15:13:44 UTC  CROP  P08 P08_c01.jpg scan_box=1503,373,1607,455 size=700x552 on=G01
2026-12-01 15:13:44 UTC  CROP  P10 P10_c01.jpg scan_box=258,800,440,910 size=700x423
2026-12-01 15:13:44 UTC  CROP  P11 P11_c01.jpg scan_box=433,764,855,850 size=700x143
2026-12-01 15:13:44 UTC  CROP  P13 P13_c01.jpg scan_box=774,904,969,985 size=700x291
2026-12-01 15:13:44 UTC  CROP  P14 P14_c01.jpg scan_box=1238,891,1433,989 size=700x352
2026-12-01 15:13:44 UTC  CROP  P16 P16_c01.jpg scan_box=555,1071,748,1152 size=700x294
2026-12-01 15:13:44 UTC  CROP  P16 P16_c02.jpg scan_box=804,1078,1070,1147 size=700x182
2026-12-01 15:13:44 UTC  CROP  P18 P18_c01.jpg scan_box=1279,1179,1632,1264 size=700x169
2026-12-01 15:13:44 UTC  CROP  P19 P19_c01.jpg scan_box=231,1531,1006,1695 size=700x148 on=page.jpg
2026-12-01 15:14:08 UTC  READINGS  places=13 letters=20 seen_sha256=de3cef562e4b0d7ebefbf40eb2aab5bf344fc69ff49de481a70d810143bf510a
2026-12-01 15:14:31 UTC  CROP  P03 P03_c02.jpg scan_box=926,123,1116,243 size=700x442
2026-12-01 15:14:31 UTC  CROP  P04 P04_c02.jpg scan_box=274,247,366,314 size=700x510
2026-12-01 15:14:31 UTC  CROP  P06 P06_c02.jpg scan_box=701,342,827,420 size=700x433
2026-12-01 15:14:31 UTC  CROP  P16 P16_c03.jpg scan_box=664,1074,740,1158 size=633x700
2026-12-01 15:14:31 UTC  CROP  P18 P18_c02.jpg scan_box=1279,1184,1639,1259 size=700x146
2026-12-01 15:14:31 UTC  CROP  P19 P19_c02.jpg scan_box=696,1467,992,1537 size=700x166
2026-12-01 15:14:31 UTC  CROP  P07 P07_c04.jpg scan_box=929,349,1609,441 size=700x95
2026-12-01 15:15:44 UTC  APPLY  places=13 changed=8 page_sha256=64f03e7605c395d7ce80e3ecf57d614a11327913723e7483f28cdd2a30344fc8 answers_sha256=526817a3d6e1fbdcd0e69e56c2bf6b603580e61b1f1a7f2435e1cd968639c891 unknown_commands=0
2026-12-01 15:15:51 UTC  DONE  all conditions hold
2026-12-01 15:45:03 UTC  DONE  all conditions hold
```
