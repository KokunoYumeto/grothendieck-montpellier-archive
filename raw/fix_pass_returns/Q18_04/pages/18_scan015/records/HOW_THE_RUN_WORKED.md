# How the run worked: Q18_04_18_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_04_18_015

Page: cote 18, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:17:36 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=17
2026-12-02 12:19:24 UTC  CROP  P01 P01_c01.jpg scan_box=516,216,706,302 size=700x317
2026-12-02 12:19:24 UTC  CROP  P03 P03_c01.jpg scan_box=1162,401,1263,470 size=700x478
2026-12-02 12:19:25 UTC  CROP  P04 P04_c01.jpg scan_box=20,510,389,741 size=700x438
2026-12-02 12:19:25 UTC  CROP  P04 P04_c02.jpg scan_box=858,626,1312,824 size=700x305
2026-12-02 12:19:26 UTC  CROP  P04 P04_c03.jpg scan_box=1321,536,1659,786 size=700x518
2026-12-02 12:19:26 UTC  CROP  P05 P05_c01.jpg scan_box=853,960,1033,1030 size=700x272
2026-12-02 12:19:27 UTC  CROP  P08 P08_c01.jpg scan_box=625,1134,785,1206 size=700x315
2026-12-02 12:19:27 UTC  CROP  P10 P10_c01.jpg scan_box=569,1239,770,1319 size=700x279
2026-12-02 12:19:28 UTC  CROP  P11 P11_c01.jpg scan_box=1098,1330,1335,1390 size=700x177
2026-12-02 12:19:28 UTC  CROP  P12 P12_c01.jpg scan_box=1375,1369,1641,1425 size=700x147
2026-12-02 12:19:29 UTC  CROP  P13 P13_c01.jpg scan_box=770,1411,1328,1483 size=700x90
2026-12-02 12:19:29 UTC  CROP  P14 P14_c01.jpg scan_box=670,1468,944,1571 size=700x263
2026-12-02 12:19:30 UTC  CROP  P15 P15_c01.jpg scan_box=762,1576,877,1657 size=700x493
2026-12-02 12:19:30 UTC  CROP  P16 P16_c01.jpg scan_box=931,1574,1078,1651 size=700x367
2026-12-02 12:19:31 UTC  CROP  P17 P17_c01.jpg scan_box=1028,1735,1362,1903 size=700x352
2026-12-02 12:19:31 UTC  CROP  P17 P17_c02.jpg scan_box=889,1881,1269,2009 size=700x236
2026-12-02 12:19:32 UTC  CROP  P19 P19_c01.jpg scan_box=1354,1056,1657,1354 size=700x688 on=G03
2026-12-02 12:21:02 UTC  CROP  P17 P17_c03.jpg scan_box=1323,1882,1646,1990 size=700x234
2026-12-02 12:22:19 UTC  READINGS  places=15 letters=30 seen_sha256=83efa7f87f0598a4d1ef4e2c06f32f35745c1dcbe950ec2bb5e031eb955fff4f
2026-12-02 12:24:22 UTC  CROP  X01 X01_c01.jpg scan_box=1157,400,1269,471 size=700x444 on=G01
2026-12-02 12:24:23 UTC  CROP  X02 X02_c01.jpg scan_box=544,394,699,497 size=700x465 on=G01
2026-12-02 12:24:23 UTC  CROP  P07 P07_c01.jpg scan_box=931,1031,1091,1104 size=700x319
2026-12-02 12:27:47 UTC  APPLY  places=15 changed=12 page_sha256=78c90d48cabfdd2f0985d8245eb78da19e7df73c13e6f67aba7ad13ecd04e795 answers_sha256=9d1bae942ed8ad39fe2d10faa4224db5a9c5e49b8b5c6b2ebeb79605b30cdf1f unknown_commands=0
2026-12-02 12:27:47 UTC  DONE  all conditions hold
2026-12-02 12:48:19 UTC  DONE  all conditions hold
```
