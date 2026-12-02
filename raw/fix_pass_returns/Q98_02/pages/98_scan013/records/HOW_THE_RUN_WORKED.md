# How the run worked: Q98_02_98_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_02_98_013

Page: cote 98, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:54 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=26
2026-12-02 09:09:03 UTC  CROP  P01 P01_c01.jpg scan_box=761,95,972,207 size=700x372
2026-12-02 09:09:04 UTC  CROP  P02 P02_c01.jpg scan_box=664,203,1089,285 size=700x135
2026-12-02 09:09:04 UTC  CROP  P04 P04_c01.jpg scan_box=1113,265,1757,456 size=700x208
2026-12-02 09:09:05 UTC  CROP  P05 P05_c01.jpg scan_box=1086,433,1284,503 size=700x247
2026-12-02 09:09:06 UTC  CROP  P07 P07_c01.jpg scan_box=962,577,1111,645 size=700x319
2026-12-02 09:09:07 UTC  CROP  P08 P08_c01.jpg scan_box=1418,546,1729,665 size=700x268
2026-12-02 09:09:07 UTC  CROP  P10 P10_c01.jpg scan_box=1613,676,1713,743 size=700x469
2026-12-02 09:09:08 UTC  CROP  P11 P11_c01.jpg scan_box=1428,841,1654,932 size=700x282
2026-12-02 09:09:09 UTC  CROP  P12 P12_c01.jpg scan_box=802,963,1027,1037 size=700x230
2026-12-02 09:09:10 UTC  CROP  P13 P13_c01.jpg scan_box=1179,950,1597,1031 size=700x136
2026-12-02 09:09:10 UTC  CROP  P14 P14_c01.jpg scan_box=327,1044,685,1144 size=700x196
2026-12-02 09:09:11 UTC  CROP  P16 P16_c01.jpg scan_box=827,1151,944,1236 size=700x509
2026-12-02 09:09:12 UTC  CROP  P17 P17_c01.jpg scan_box=934,1237,1331,1350 size=700x199
2026-12-02 09:09:13 UTC  CROP  P17 P17_c02.jpg scan_box=1554,1223,1731,1326 size=700x407
2026-12-02 09:09:13 UTC  CROP  P18 P18_c01.jpg scan_box=347,1380,623,1467 size=700x221
2026-12-02 09:09:14 UTC  CROP  P19 P19_c01.jpg scan_box=1165,1361,1424,1427 size=700x178
2026-12-02 09:09:15 UTC  CROP  P20 P20_c01.jpg scan_box=336,1463,880,1558 size=700x122
2026-12-02 09:09:15 UTC  CROP  P21 P21_c01.jpg scan_box=547,1583,772,1655 size=700x224
2026-12-02 09:09:16 UTC  CROP  P22 P22_c01.jpg scan_box=1058,1643,1408,1741 size=700x196
2026-12-02 09:09:17 UTC  CROP  P24 P24_c01.jpg scan_box=1299,1812,1631,1894 size=700x173
2026-12-02 09:09:18 UTC  CROP  P26 P26_c01.jpg scan_box=545,2023,1073,2109 size=700x114
2026-12-02 09:09:18 UTC  CROP  P27 P27_c01.jpg scan_box=41,275,582,483 size=700x269 on=G01
2026-12-02 09:09:19 UTC  CROP  P27 P27_c02.jpg scan_box=47,476,364,686 size=700x464 on=G01
2026-12-02 09:10:26 UTC  READINGS  places=22 letters=44 seen_sha256=c4e8ec75a7b1d7c811d5a45ee423d5e62d073af32a5c9c057f8e0791d7ca1d3d
2026-12-02 09:12:25 UTC  APPLY  places=22 changed=7 page_sha256=dbc3be44a84b02a1f47500e8f2bf7dc4457689f0a7e1b852af1e7e7847c8d969 answers_sha256=d1ee7153d39c9130cf8c888da82a9f71bdd7a21eb65c22c8879a26be24f9b08a unknown_commands=0
2026-12-02 09:12:25 UTC  DONE  all conditions hold
2026-12-02 09:38:36 UTC  APPLY  places=22 changed=11 page_sha256=596dbdc5625a4f02ba326f3913b4d1d603f60d33b8902bb90cb64db18f4768ea answers_sha256=fadf692f10d89daf69354291d32b03ef938a0a9016f320596e37bb78bae6beac unknown_commands=0
2026-12-02 09:38:36 UTC  DONE  all conditions hold
2026-12-02 09:39:34 UTC  DONE  all conditions hold
```
