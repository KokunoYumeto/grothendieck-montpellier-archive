# How the run worked: Q100_05_100_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_05_100_029

Page: cote 100, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 20:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:51:39 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=44
2026-12-02 19:52:49 UTC  CROP  P03 P03_c01.jpg scan_box=1328,253,1399,309 size=700x552
2026-12-02 19:52:49 UTC  CROP  P04 P04_c01.jpg scan_box=1523,250,1673,326 size=700x355
2026-12-02 19:52:50 UTC  CROP  P05 P05_c01.jpg scan_box=1052,307,1227,364 size=700x228
2026-12-02 19:52:50 UTC  CROP  P09 P09_c01.jpg scan_box=58,258,358,440 size=700x425
2026-12-02 19:52:50 UTC  CROP  P09 P09_c02.jpg scan_box=343,240,633,431 size=700x461
2026-12-02 19:52:51 UTC  CROP  P11 P11_c01.jpg scan_box=706,648,798,693 size=700x342
2026-12-02 19:52:51 UTC  CROP  P12 P12_c01.jpg scan_box=1314,645,1428,699 size=700x332
2026-12-02 19:52:52 UTC  CROP  P13 P13_c01.jpg scan_box=351,715,443,766 size=700x388
2026-12-02 19:52:52 UTC  CROP  P16 P16_c01.jpg scan_box=676,777,775,830 size=700x375
2026-12-02 19:52:52 UTC  CROP  P17 P17_c01.jpg scan_box=825,758,1007,816 size=700x223
2026-12-02 19:52:53 UTC  CROP  P18 P18_c01.jpg scan_box=1258,764,1519,815 size=700x137
2026-12-02 19:52:53 UTC  CROP  P19 P19_c01.jpg scan_box=721,903,984,983 size=700x213
2026-12-02 19:52:54 UTC  CROP  P20 P20_c01.jpg scan_box=1178,919,1373,978 size=700x212
2026-12-02 19:52:54 UTC  CROP  P22 P22_c01.jpg scan_box=365,1047,573,1099 size=700x175
2026-12-02 19:52:54 UTC  CROP  P23 P23_c01.jpg scan_box=572,1125,789,1199 size=700x239
2026-12-02 19:52:55 UTC  CROP  P26 P26_c01.jpg scan_box=690,1201,805,1261 size=700x365
2026-12-02 19:52:55 UTC  CROP  P27 P27_c01.jpg scan_box=786,1239,953,1322 size=700x348
2026-12-02 19:52:56 UTC  CROP  P29 P29_c01.jpg scan_box=1130,1258,1303,1335 size=700x312
2026-12-02 19:52:56 UTC  CROP  P32 P32_c01.jpg scan_box=1127,1350,1209,1406 size=700x478
2026-12-02 19:52:56 UTC  CROP  P34 P34_c01.jpg scan_box=958,1418,1338,1496 size=700x144
2026-12-02 19:52:57 UTC  CROP  P35 P35_c01.jpg scan_box=607,1477,785,1552 size=700x295
2026-12-02 19:52:58 UTC  CROP  P38 P38_c01.jpg scan_box=354,1689,530,1752 size=700x251
2026-12-02 19:52:58 UTC  CROP  P39 P39_c01.jpg scan_box=886,1679,1116,1745 size=700x201
2026-12-02 19:52:58 UTC  CROP  P41 P41_c01.jpg scan_box=683,1904,1091,1969 size=700x112
2026-12-02 19:52:59 UTC  CROP  P42 P42_c01.jpg scan_box=814,1965,1094,2019 size=700x135
2026-12-02 19:52:59 UTC  CROP  P43 P43_c01.jpg scan_box=1171,1951,1415,2018 size=700x192
2026-12-02 19:54:31 UTC  READINGS  places=25 letters=46 seen_sha256=ba134ae7ace5ad7e17c285eaabd6deb936d65715508b422163f6abde0b626ecf
2026-12-02 19:56:12 UTC  CROP  X01 X01_c01.jpg scan_box=784,582,940,637 size=700x247 on=G02
2026-12-02 19:56:13 UTC  CROP  X02 X02_c01.jpg scan_box=852,1768,1306,1830 size=700x96 on=G05
2026-12-02 19:58:13 UTC  APPLY  places=25 changed=14 page_sha256=9321d1b5f9064031cdf340d3c1eee7457ee83dc8649b91e7690de4462e1b69a9 answers_sha256=e1cabc3e1b88510f8445fd0b864636d921a83c2ea630bbd66f1b86f3a3cec573 unknown_commands=0
2026-12-02 19:58:13 UTC  DONE  all conditions hold
2026-12-02 20:07:56 UTC  APPLY  places=25 changed=14 page_sha256=717106da0cad45755200cf8aaa7523c51a7990ab596ef485819d10f9f68ed4c3 answers_sha256=187457ecea58c0d9e79bd0668143eabe4351eb43082c34906d9ad4d1513730bb unknown_commands=0
2026-12-02 20:07:56 UTC  DONE  all conditions hold
2026-12-02 20:08:34 UTC  DONE  all conditions hold
```
