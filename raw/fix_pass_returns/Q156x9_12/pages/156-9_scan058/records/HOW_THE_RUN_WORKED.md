# How the run worked: Q156x9_12_156-9_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_12_156-9_058

Page: cote 156-9, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 14:20:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:48 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=15
2026-12-03 14:14:58 UTC  CROP  P01 P01_c01.jpg scan_box=340,237,544,360 size=700x422
2026-12-03 14:14:58 UTC  CROP  P02 P02_c01.jpg scan_box=1064,468,1411,559 size=700x184
2026-12-03 14:14:58 UTC  CROP  P03 P03_c01.jpg scan_box=909,547,1233,671 size=700x268
2026-12-03 14:14:58 UTC  CROP  P03 P03_c02.jpg scan_box=1240,558,1659,675 size=700x195
2026-12-03 14:14:58 UTC  CROP  P04 P04_c01.jpg scan_box=282,650,533,751 size=700x282
2026-12-03 14:14:59 UTC  CROP  P04 P04_c02.jpg scan_box=1053,656,1396,749 size=700x190
2026-12-03 14:14:59 UTC  CROP  P06 P06_c01.jpg scan_box=679,742,748,840 size=493x700
2026-12-03 14:14:59 UTC  CROP  P07 P07_c01.jpg scan_box=558,856,978,969 size=700x188
2026-12-03 14:14:59 UTC  CROP  P08 P08_c01.jpg scan_box=509,973,921,1081 size=700x183
2026-12-03 14:14:59 UTC  CROP  P09 P09_c01.jpg scan_box=1056,964,1277,1090 size=700x399
2026-12-03 14:14:59 UTC  CROP  P10 P10_c01.jpg scan_box=1107,1078,1187,1156 size=700x682
2026-12-03 14:15:00 UTC  CROP  P11 P11_c01.jpg scan_box=691,1182,1118,1301 size=700x195
2026-12-03 14:15:00 UTC  CROP  P12 P12_c01.jpg scan_box=655,1474,1090,1569 size=700x153
2026-12-03 14:15:00 UTC  CROP  P14 P14_c01.jpg scan_box=589,2038,867,2119 size=700x204
2026-12-03 14:15:00 UTC  CROP  P15 P15_c01.jpg scan_box=635,2108,845,2220 size=700x373
2026-12-03 14:15:00 UTC  CROP  P15 P15_c02.jpg scan_box=1121,2117,1321,2232 size=700x402
2026-12-03 14:16:37 UTC  READINGS  places=13 letters=22 seen_sha256=be58e1d7466fc977ee01e95dadf7bdba3c397a18639b944fb378ea4f14305700
2026-12-03 14:19:00 UTC  CROP  P09 P09_c02.jpg scan_box=1294,971,1654,1096 size=700x243
2026-12-03 14:19:00 UTC  CROP  X01 X01_c01.jpg scan_box=833,261,955,340 size=700x453 on=G01
2026-12-03 14:19:00 UTC  CROP  X02 X02_c01.jpg scan_box=1501,253,1633,338 size=700x451 on=G01
2026-12-03 14:19:01 UTC  CROP  X03 X03_c01.jpg scan_box=269,358,382,438 size=700x496 on=G01
2026-12-03 14:19:01 UTC  CROP  X04 X04_c01.jpg scan_box=296,749,594,862 size=700x265 on=G02
2026-12-03 14:19:01 UTC  CROP  X05 X05_c01.jpg scan_box=726,953,920,1090 size=700x494 on=G02
2026-12-03 14:19:01 UTC  CROP  X06 X06_c01.jpg scan_box=595,1571,704,1656 size=700x546 on=G03
2026-12-03 14:19:01 UTC  CROP  X07 X07_c01.jpg scan_box=903,1937,1073,2038 size=700x416 on=G04
2026-12-03 14:19:02 UTC  CROP  X08 X08_c01.jpg scan_box=1032,2202,1128,2281 size=700x576 on=G04
2026-12-03 14:20:23 UTC  APPLY  places=13 changed=20 page_sha256=99448070a722976338123319974de3ce08edfefca5cbe3f35241f349fb64b889 answers_sha256=d07f796f37a55b8309c4859ea70fd3f50ffa9de2b9a2633452249d9ccddec3f2 unknown_commands=0
2026-12-03 14:20:23 UTC  DONE-NOT-YET  1 missing
2026-12-03 14:20:35 UTC  CROP  P13 P13_c01.jpg scan_box=954,1949,1063,2037 size=700x565 on=G04
2026-12-03 14:20:40 UTC  APPLY  places=13 changed=20 page_sha256=99448070a722976338123319974de3ce08edfefca5cbe3f35241f349fb64b889 answers_sha256=d07f796f37a55b8309c4859ea70fd3f50ffa9de2b9a2633452249d9ccddec3f2 unknown_commands=0
2026-12-03 14:20:40 UTC  DONE  all conditions hold
```
