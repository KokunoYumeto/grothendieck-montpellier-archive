# How the run worked: Q57_38_57_285

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_38_57_285

Page: cote 57, scan 285. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:45:06 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-03 20:45:15 UTC  CROP  P02 P02_c01.jpg scan_box=620,189,838,280 size=700x292
2026-12-03 20:45:15 UTC  CROP  P09 P09_c01.jpg scan_box=290,990,660,1076 size=700x163
2026-12-03 20:45:15 UTC  CROP  P10 P10_c01.jpg scan_box=1241,1248,1680,1371 size=700x196 on=page.jpg
2026-12-03 20:45:15 UTC  CROP  P11 P11_c01.jpg scan_box=287,1488,1109,1562 size=700x63
2026-12-03 20:45:15 UTC  CROP  P12 P12_c01.jpg scan_box=294,1560,574,1663 size=700x258
2026-12-03 20:45:15 UTC  CROP  P13 P13_c01.jpg scan_box=1155,1570,1394,1647 size=700x226
2026-12-03 20:45:15 UTC  CROP  P14 P14_c01.jpg scan_box=682,1730,1321,1826 size=700x105
2026-12-03 20:45:15 UTC  CROP  P15 P15_c01.jpg scan_box=1373,1715,1662,1807 size=700x223
2026-12-03 20:45:16 UTC  CROP  P16 P16_c01.jpg scan_box=800,1836,956,1922 size=700x386
2026-12-03 20:45:16 UTC  CROP  P17 P17_c01.jpg scan_box=823,1912,1078,2017 size=700x288
2026-12-03 20:45:16 UTC  CROP  P18 P18_c01.jpg scan_box=1228,1921,1401,2027 size=700x429
2026-12-03 20:45:16 UTC  CROP  P19 P19_c01.jpg scan_box=749,2019,1112,2107 size=700x170
2026-12-03 20:45:16 UTC  CROP  P20 P20_c01.jpg scan_box=1146,2005,1334,2112 size=700x398
2026-12-03 20:45:28 UTC  CROP  P09 P09_c02.jpg scan_box=1227,861,1627,965 size=700x182
2026-12-03 20:45:28 UTC  CROP  P14 P14_c02.jpg scan_box=811,1734,1034,1838 size=700x326
2026-12-03 20:45:39 UTC  READINGS  places=13 letters=25 seen_sha256=87063d0b1b7df57f06283ecc72a6137aeb6db1d9565c5ef7e46175c9fc48d2c1
2026-12-03 20:45:44 UTC  CROP  X01 X01_c01.jpg scan_box=832,461,1680,576 size=700x95 on=page.jpg
2026-12-03 20:46:08 UTC  APPLY  places=13 changed=5 page_sha256=cb1a2493f9c1962ba554b9a334a77594e5296886d4c19f4d59ffdb5c68e000a8 answers_sha256=8621b7f2621b0b9bf80323d51907e21e353590cb41a6cd8cee0b91dd68db2323 unknown_commands=0
2026-12-03 20:46:08 UTC  DONE  all conditions hold
2026-12-03 20:48:10 UTC  DONE  all conditions hold
```
