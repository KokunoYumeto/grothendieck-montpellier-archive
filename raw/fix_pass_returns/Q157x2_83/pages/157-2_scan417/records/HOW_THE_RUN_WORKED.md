# How the run worked: Q157x2_83_157-2_417

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_83_157-2_417

Page: cote 157-2, scan 417. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |

Changed without a close-up: P20 (none (G05 x0.76)).

## The log

```
2026-12-03 15:40:02 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=21
2026-12-03 15:41:24 UTC  CROP  P01 P01_c01.jpg scan_box=262,104,647,183 size=700x144
2026-12-03 15:41:24 UTC  CROP  P05 P05_c01.jpg scan_box=1425,170,1522,243 size=700x527
2026-12-03 15:41:24 UTC  CROP  P06 P06_c01.jpg scan_box=877,270,1059,346 size=700x292
2026-12-03 15:41:24 UTC  CROP  P07 P07_c01.jpg scan_box=1155,349,1468,442 size=700x208
2026-12-03 15:41:25 UTC  CROP  P08 P08_c01.jpg scan_box=597,477,778,737 size=487x700
2026-12-03 15:41:25 UTC  CROP  P08 P08_c02.jpg scan_box=829,458,1182,710 size=700x500
2026-12-03 15:41:25 UTC  CROP  P08 P08_c03.jpg scan_box=764,721,1191,894 size=700x284
2026-12-03 15:41:25 UTC  CROP  P09 P09_c01.jpg scan_box=573,898,842,1005 size=700x278
2026-12-03 15:41:26 UTC  CROP  P10 P10_c01.jpg scan_box=651,1016,988,1120 size=700x216
2026-12-03 15:41:26 UTC  CROP  P10 P10_c02.jpg scan_box=1025,1001,1366,1104 size=700x211
2026-12-03 15:41:26 UTC  CROP  P13 P13_c01.jpg scan_box=629,1488,768,1713 size=432x700
2026-12-03 15:41:26 UTC  CROP  P13 P13_c02.jpg scan_box=801,1481,1140,1701 size=700x454
2026-12-03 15:41:27 UTC  CROP  P16 P16_c01.jpg scan_box=1004,1885,1138,2014 size=700x674
2026-12-03 15:41:27 UTC  CROP  P18 P18_c01.jpg scan_box=480,2056,603,2145 size=700x507
2026-12-03 15:41:27 UTC  CROP  P19 P19_c01.jpg scan_box=948,1995,1125,2091 size=700x380
2026-12-03 15:41:27 UTC  CROP  P21 P21_c01.jpg scan_box=930,2271,1418,2353 size=700x118
2026-12-03 15:45:53 UTC  READINGS  places=13 letters=13 seen_sha256=08636ad046595839b9a70df549c5f24960923cb89f6269ec34c78ab14455cd69
2026-12-03 15:51:48 UTC  APPLY  places=13 changed=13 page_sha256=ef6fd5f4ab94358b4fb8c3709d8fae3f28cbb75199785c9adf6b358e9f0132a2 answers_sha256=79d4ac5df6b2beda22813aa329f2464c2e821cd2800b46ec0aa92df39f975a92 unknown_commands=0
2026-12-03 15:51:48 UTC  DONE  all conditions hold
2026-12-03 15:53:16 UTC  DONE  all conditions hold
2026-12-03 16:00:57 UTC  DONE  all conditions hold
```
