# How the run worked: N34_02_34_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_02_34_030

Page: cote 34, scan 30. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 20 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:54:20 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=20
2026-12-01 17:55:36 UTC  CROP  P03 P03_c01.jpg scan_box=572,65,1230,146 size=700x86
2026-12-01 17:55:36 UTC  CROP  P05 P05_c01.jpg scan_box=183,251,289,329 size=700x515
2026-12-01 17:55:36 UTC  CROP  P08 P08_c01.jpg scan_box=1270,554,1609,629 size=700x155
2026-12-01 17:55:36 UTC  CROP  P09 P09_c01.jpg scan_box=202,639,389,747 size=700x404
2026-12-01 17:55:36 UTC  CROP  P10 P10_c01.jpg scan_box=386,641,1039,723 size=700x88
2026-12-01 17:55:36 UTC  CROP  P11 P11_c01.jpg scan_box=1042,641,1210,729 size=700x367
2026-12-01 17:55:37 UTC  CROP  P12 P12_c01.jpg scan_box=1211,630,1310,714 size=700x594
2026-12-01 17:55:37 UTC  CROP  P13 P13_c01.jpg scan_box=1316,624,1422,714 size=700x594
2026-12-01 17:55:37 UTC  CROP  P14 P14_c01.jpg scan_box=399,729,901,832 size=700x144
2026-12-01 17:55:37 UTC  CROP  P15 P15_c01.jpg scan_box=913,730,1195,829 size=700x246
2026-12-01 17:55:37 UTC  CROP  P16 P16_c01.jpg scan_box=1232,729,1656,828 size=700x163
2026-12-01 17:55:37 UTC  CROP  P17 P17_c01.jpg scan_box=203,843,747,956 size=700x145
2026-12-01 17:55:38 UTC  CROP  P18 P18_c01.jpg scan_box=212,938,790,1032 size=700x114
2026-12-01 17:55:38 UTC  CROP  P23 P23_c01.jpg scan_box=950,1215,1177,1272 size=700x176
2026-12-01 17:55:38 UTC  CROP  P26 P26_c01.jpg scan_box=528,1330,970,1445 size=700x182
2026-12-01 17:55:38 UTC  CROP  P27 P27_c01.jpg scan_box=1381,1337,1652,1449 size=700x289
2026-12-01 17:55:38 UTC  CROP  P32 P32_c01.jpg scan_box=760,1597,1275,1702 size=700x143
2026-12-01 17:55:38 UTC  CROP  P33 P33_c01.jpg scan_box=696,1717,797,1797 size=700x554
2026-12-01 17:55:39 UTC  CROP  P37 P37_c01.jpg scan_box=1312,1757,1658,1873 size=700x235
2026-12-01 17:55:39 UTC  CROP  P38 P38_c01.jpg scan_box=18,770,208,1121 size=379x700 on=G02
2026-12-01 17:56:44 UTC  READINGS  places=20 letters=40 seen_sha256=dcfb3abeea9aca98e5fc1748d1b79de01b7652e201988bfc74be13fd0fc2db2b
2026-12-01 17:57:35 UTC  CROP  P08 P08_c02.jpg scan_box=1172,584,1309,648 size=700x327
2026-12-01 17:59:25 UTC  READINGS  places=20 letters=40 seen_sha256=ee461484bf115eb4c7faaebc0a4bb71a5882374d9674b92a2fe4adc714e3ee0a
2026-12-01 17:59:26 UTC  APPLY  places=20 changed=6 page_sha256=6cc63b253a82a1572486a90fec3497628b5b04805de4861ab97762d64aacb422 answers_sha256=4d1f221c1eb6d5546605b2ae600add86f2c4821c08868207256f930f58a3c84f unknown_commands=0
2026-12-01 17:59:26 UTC  DONE  all conditions hold
2026-12-01 18:05:25 UTC  DONE  all conditions hold
```
