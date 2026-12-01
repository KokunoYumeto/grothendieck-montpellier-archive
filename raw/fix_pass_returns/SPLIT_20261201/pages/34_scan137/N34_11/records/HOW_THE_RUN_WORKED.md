# How the run worked: N34_11_34_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_11_34_137

Page: cote 34, scan 137. Written by tools/done.py from out/progress.log, 2026-12-01 18:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:52:43 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-01 17:53:49 UTC  CROP  P03 P03_c01.jpg scan_box=1222,45,1552,151 size=700x225
2026-12-01 17:53:49 UTC  CROP  P04 P04_c01.jpg scan_box=621,160,850,234 size=700x226
2026-12-01 17:53:49 UTC  CROP  P09 P09_c01.jpg scan_box=1056,423,1146,482 size=700x459
2026-12-01 17:53:49 UTC  CROP  P10 P10_c01.jpg scan_box=1181,421,1256,475 size=700x504
2026-12-01 17:53:49 UTC  CROP  P11 P11_c01.jpg scan_box=1279,407,1559,484 size=700x192
2026-12-01 17:53:50 UTC  CROP  P13 P13_c01.jpg scan_box=869,595,1074,688 size=700x318
2026-12-01 17:53:50 UTC  CROP  P17 P17_c01.jpg scan_box=1436,984,1568,1045 size=700x323
2026-12-01 17:53:50 UTC  CROP  P18 P18_c01.jpg scan_box=1021,1045,1442,1140 size=700x158
2026-12-01 17:53:50 UTC  CROP  P19 P19_c01.jpg scan_box=293,1205,594,1281 size=700x177
2026-12-01 17:53:50 UTC  CROP  P20 P20_c01.jpg scan_box=856,1178,1103,1236 size=700x164
2026-12-01 17:53:50 UTC  CROP  P24 P24_c01.jpg scan_box=330,1541,677,1651 size=700x222
2026-12-01 17:53:51 UTC  CROP  P25 P25_c01.jpg scan_box=678,1546,853,1630 size=700x336
2026-12-01 17:53:51 UTC  CROP  P26 P26_c01.jpg scan_box=1408,1566,1598,1634 size=700x251
2026-12-01 17:53:51 UTC  CROP  P27 P27_c01.jpg scan_box=682,1608,1140,1704 size=700x147
2026-12-01 17:53:51 UTC  CROP  P29 P29_c01.jpg scan_box=1175,1672,1432,1764 size=700x251
2026-12-01 17:53:51 UTC  CROP  P30 P30_c01.jpg scan_box=495,1733,1033,1830 size=700x126
2026-12-01 17:53:52 UTC  CROP  P34 P34_c01.jpg scan_box=1295,1793,1513,1865 size=700x231
2026-12-01 17:53:52 UTC  CROP  P35 P35_c01.jpg scan_box=368,1879,700,1974 size=700x200
2026-12-01 17:53:52 UTC  CROP  P39 P39_c01.jpg scan_box=1076,1944,1310,2006 size=700x185
2026-12-01 17:53:52 UTC  CROP  P41 P41_c01.jpg scan_box=59,1902,283,2005 size=700x322 on=G05
2026-12-01 17:55:23 UTC  READINGS  places=20 letters=40 seen_sha256=02adc20c8e97c4e44613b9364ac69a8b447569dc9cde8d19516bf2dbfc7627b8
2026-12-01 17:57:07 UTC  CROP  P13 P13_c02.jpg scan_box=658,642,949,697 size=700x132
2026-12-01 17:57:13 UTC  CROP  P12 P12_c01.jpg scan_box=566,540,745,616 size=700x297
2026-12-01 17:58:58 UTC  APPLY  places=20 changed=10 page_sha256=151f9203025535dc7864bb2016f381bdaffe9311636b183474757fccbd08e310 answers_sha256=13be9db78ce930fe4ef967aa60b3aeb87d042f39c629b310dde73af51a60aadd unknown_commands=0
2026-12-01 17:58:58 UTC  DONE  all conditions hold
2026-12-01 18:13:35 UTC  APPLY  places=20 changed=10 page_sha256=151f9203025535dc7864bb2016f381bdaffe9311636b183474757fccbd08e310 answers_sha256=ea62c45ed562d23dc4bd0dbf561b7ae36fd0c232f2335413621e09c775d0bcad unknown_commands=0
2026-12-01 18:13:35 UTC  DONE  all conditions hold
2026-12-01 18:14:28 UTC  DONE  all conditions hold
```
