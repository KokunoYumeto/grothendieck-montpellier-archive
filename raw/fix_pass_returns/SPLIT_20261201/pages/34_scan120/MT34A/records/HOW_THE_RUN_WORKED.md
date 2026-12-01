# How the run worked: MT34A_34_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_120

Page: cote 34, scan 120. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:36:53 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 14:37:17 UTC  CROP  P01 P01_c01.jpg scan_box=591,18,937,111 size=700x188
2026-12-01 14:37:18 UTC  CROP  P01 P01_c02.jpg scan_box=951,15,1384,96 size=700x131
2026-12-01 14:37:18 UTC  CROP  P02 P02_c01.jpg scan_box=581,161,894,240 size=700x177
2026-12-01 14:37:19 UTC  CROP  P02 P02_c02.jpg scan_box=980,158,1224,246 size=700x252
2026-12-01 14:37:19 UTC  CROP  P04 P04_c01.jpg scan_box=1125,343,1255,403 size=700x323
2026-12-01 14:37:20 UTC  CROP  P05 P05_c01.jpg scan_box=889,402,1329,484 size=700x130
2026-12-01 14:37:20 UTC  CROP  P06 P06_c01.jpg scan_box=432,501,567,572 size=700x368
2026-12-01 14:37:21 UTC  CROP  P07 P07_c01.jpg scan_box=299,594,431,669 size=700x398
2026-12-01 14:37:22 UTC  CROP  P11 P11_c01.jpg scan_box=695,1250,1089,1326 size=700x135
2026-12-01 14:37:22 UTC  CROP  P11 P11_c02.jpg scan_box=1097,1229,1524,1319 size=700x148
2026-12-01 14:37:23 UTC  CROP  P12 P12_c01.jpg scan_box=610,1394,1070,1472 size=700x119
2026-12-01 14:37:23 UTC  CROP  P12 P12_c02.jpg scan_box=794,1362,1111,1427 size=700x144
2026-12-01 14:37:24 UTC  CROP  P12 P12_c03.jpg scan_box=1180,1365,1498,1442 size=700x169
2026-12-01 14:37:24 UTC  CROP  P14 P14_c01.jpg scan_box=300,1573,397,1653 size=700x577
2026-12-01 14:37:25 UTC  CROP  P15 P15_c01.jpg scan_box=1257,1550,1348,1617 size=700x515
2026-12-01 14:37:26 UTC  CROP  P16 P16_c01.jpg scan_box=1154,1598,1352,1671 size=700x258
2026-12-01 14:37:26 UTC  CROP  P17 P17_c01.jpg scan_box=979,1670,1231,1723 size=700x147
2026-12-01 14:37:49 UTC  READINGS  places=12 letters=24 seen_sha256=7f906131d304d2919a3a31a6e78a587dc912e22ff39c5b6e6fde71c2b6eaf373
2026-12-01 14:38:00 UTC  CROP  P04 P04_c02.jpg scan_box=1171,345,1257,401 size=700x456
2026-12-01 14:38:01 UTC  CROP  P11 P11_c03.jpg scan_box=275,1382,550,1446 size=700x163
2026-12-01 14:38:01 UTC  CROP  P12 P12_c04.jpg scan_box=918,1372,1297,1461 size=700x164
2026-12-01 14:38:02 UTC  CROP  P12 P12_c05.jpg scan_box=1099,1364,1501,1442 size=700x136
2026-12-01 14:38:02 UTC  CROP  P15 P15_c02.jpg scan_box=802,1545,1385,1634 size=700x107
2026-12-01 14:38:03 UTC  CROP  P16 P16_c02.jpg scan_box=293,1624,635,1700 size=700x156
2026-12-01 14:38:04 UTC  CROP  P17 P17_c02.jpg scan_box=299,1804,607,1882 size=700x177
2026-12-01 14:39:01 UTC  APPLY  places=12 changed=3 page_sha256=471a9fb3b8e8158facf215e8024414f0eac344688976eeaf6c1e2076fb3a481f answers_sha256=d76968a2c0ec93273d7427fe13d6b77e96a47a3d6b46aa6852f607b178a6e6a4 unknown_commands=0
2026-12-01 14:39:02 UTC  DONE  all conditions hold
2026-12-01 14:47:53 UTC  READINGS  places=12 letters=24 seen_sha256=f7f652fc6ba9f42f5e3ebedda90eb98a10499b4344fd25b063e58885c9acd1e8
2026-12-01 14:47:54 UTC  APPLY  places=12 changed=3 page_sha256=471a9fb3b8e8158facf215e8024414f0eac344688976eeaf6c1e2076fb3a481f answers_sha256=b0039387bc5bc21b433e3aaf9280389e85730b5bd3797e97ae3a9c35023a7792 unknown_commands=0
2026-12-01 14:47:54 UTC  DONE  all conditions hold
2026-12-01 14:48:08 UTC  DONE  all conditions hold
```
