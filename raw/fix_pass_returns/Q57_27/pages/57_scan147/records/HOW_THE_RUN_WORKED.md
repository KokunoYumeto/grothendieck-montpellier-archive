# How the run worked: Q57_27_57_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_27_57_147

Page: cote 57, scan 147. Written by tools/done.py from out/progress.log, 2026-12-03 11:53:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:44:14 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=14
2026-12-03 11:46:04 UTC  CROP  P03 P03_c01.jpg scan_box=321,269,394,333 size=700x614
2026-12-03 11:46:04 UTC  CROP  P03 P03_c02.jpg scan_box=463,254,712,343 size=700x250
2026-12-03 11:46:05 UTC  CROP  P04 P04_c01.jpg scan_box=1074,271,1135,333 size=689x700
2026-12-03 11:46:05 UTC  CROP  P05 P05_c01.jpg scan_box=202,393,669,517 size=700x186
2026-12-03 11:46:05 UTC  CROP  P05 P05_c02.jpg scan_box=921,395,1198,510 size=700x291
2026-12-03 11:46:05 UTC  CROP  P06 P06_c01.jpg scan_box=1322,490,1620,624 size=700x315 on=page.jpg
2026-12-03 11:46:05 UTC  CROP  P07 P07_c01.jpg scan_box=1203,660,1381,763 size=700x405
2026-12-03 11:46:06 UTC  CROP  P08 P08_c01.jpg scan_box=724,751,1502,856 size=700x94
2026-12-03 11:46:06 UTC  CROP  P09 P09_c01.jpg scan_box=742,877,981,1027 size=700x439
2026-12-03 11:46:06 UTC  CROP  P10 P10_c01.jpg scan_box=552,1025,1056,1096 size=700x99
2026-12-03 11:46:06 UTC  CROP  P12 P12_c01.jpg scan_box=427,1202,767,1287 size=700x175
2026-12-03 11:46:07 UTC  CROP  P12 P12_c02.jpg scan_box=773,1174,1185,1283 size=700x185
2026-12-03 11:46:07 UTC  CROP  P13 P13_c01.jpg scan_box=805,1215,1423,1281 size=700x75
2026-12-03 11:46:07 UTC  CROP  P14 P14_c01.jpg scan_box=304,1301,605,1392 size=700x212
2026-12-03 11:46:07 UTC  CROP  P15 P15_c01.jpg scan_box=644,1886,1353,2055 size=700x167
2026-12-03 11:46:07 UTC  CROP  P16 P16_c01.jpg scan_box=42,1165,265,1339 size=700x546 on=G04
2026-12-03 11:47:55 UTC  READINGS  places=13 letters=25 seen_sha256=2b1fd9a8d5fe0f0497efd97996d35447d85f93a62ed19b33a0443696b2ce4e78
2026-12-03 11:49:15 UTC  CROP  P05 P05_c03.jpg scan_box=365,564,473,639 size=700x486
2026-12-03 11:53:22 UTC  APPLY  places=13 changed=11 page_sha256=6df8a32cb5375c2019b17e478b359ca23453d5dcc6f6f6022493def1c1a88079 answers_sha256=219a3ac5246bdeaf10982273c4488ead0e2d3d7ccde1c257d7999fd876beca8d unknown_commands=0
2026-12-03 11:53:22 UTC  DONE  all conditions hold
```
