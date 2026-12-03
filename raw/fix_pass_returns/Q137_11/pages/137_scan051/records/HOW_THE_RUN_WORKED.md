# How the run worked: Q137_11_137_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_11_137_051

Page: cote 137, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 14:20:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 12 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:34 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=26
2026-12-03 14:14:47 UTC  CROP  P01 P01_c01.jpg scan_box=807,136,972,193 size=700x242
2026-12-03 14:14:47 UTC  CROP  P02 P02_c01.jpg scan_box=299,251,612,339 size=700x197
2026-12-03 14:14:47 UTC  CROP  P03 P03_c01.jpg scan_box=688,239,818,314 size=700x404
2026-12-03 14:14:48 UTC  CROP  P04 P04_c01.jpg scan_box=965,243,1227,323 size=700x214
2026-12-03 14:14:48 UTC  CROP  P05 P05_c01.jpg scan_box=241,348,546,417 size=700x158
2026-12-03 14:14:48 UTC  CROP  P07 P07_c01.jpg scan_box=232,480,910,610 size=700x134 on=G02
2026-12-03 14:14:48 UTC  CROP  P08 P08_c01.jpg scan_box=235,597,660,673 size=700x125
2026-12-03 14:14:48 UTC  CROP  P09 P09_c01.jpg scan_box=621,658,1390,735 size=700x70
2026-12-03 14:14:48 UTC  CROP  P10 P10_c01.jpg scan_box=930,763,1298,833 size=700x133
2026-12-03 14:14:48 UTC  CROP  P11 P11_c01.jpg scan_box=333,845,718,921 size=700x138
2026-12-03 14:14:49 UTC  CROP  P12 P12_c01.jpg scan_box=265,918,855,1104 size=700x221 on=G03
2026-12-03 14:14:49 UTC  CROP  P13 P13_c01.jpg scan_box=666,1114,995,1182 size=700x145
2026-12-03 14:14:49 UTC  CROP  P14 P14_c01.jpg scan_box=288,1182,657,1244 size=700x118
2026-12-03 14:14:49 UTC  CROP  P15 P15_c01.jpg scan_box=1073,1164,1359,1245 size=700x198
2026-12-03 14:14:49 UTC  CROP  P16 P16_c01.jpg scan_box=482,1264,574,1329 size=700x495
2026-12-03 14:14:49 UTC  CROP  P17 P17_c01.jpg scan_box=572,1256,846,1329 size=700x186
2026-12-03 14:14:49 UTC  CROP  P18 P18_c01.jpg scan_box=692,1345,941,1403 size=700x163
2026-12-03 14:14:50 UTC  CROP  P19 P19_c01.jpg scan_box=425,1409,731,1479 size=700x160 on=G04
2026-12-03 14:15:34 UTC  CROP  P20 P20_c01.jpg scan_box=559,1543,808,1603 size=700x169
2026-12-03 14:15:34 UTC  CROP  P21 P21_c01.jpg scan_box=797,1588,1109,1647 size=700x132
2026-12-03 14:15:34 UTC  CROP  P22 P22_c01.jpg scan_box=420,1685,1069,1767 size=700x88 on=page.jpg
2026-12-03 14:15:34 UTC  CROP  P24 P24_c01.jpg scan_box=1306,1923,1403,1975 size=700x375
2026-12-03 14:15:34 UTC  CROP  P26 P26_c01.jpg scan_box=531,2033,858,2109 size=700x163
2026-12-03 14:15:35 UTC  CROP  P28 P28_c01.jpg scan_box=982,169,1464,354 size=700x269 on=G01
2026-12-03 14:15:35 UTC  CROP  P29 P29_c01.jpg scan_box=70,1003,350,1250 size=700x618 on=page.jpg
2026-12-03 14:15:35 UTC  CROP  P30 P30_c01.jpg scan_box=33,132,166,336 size=456x700 on=page.jpg
2026-12-03 14:15:35 UTC  CROP  P31 P31_c01.jpg scan_box=125,51,807,140 size=700x91 on=page.jpg
2026-12-03 14:16:49 UTC  READINGS  places=27 letters=51 seen_sha256=3edff789a02e827cafa6ccc2848ba23c786e06350701179cca2fa93ed45e90ff
2026-12-03 14:18:11 UTC  CROP  P28 P28_c02.jpg scan_box=952,174,1432,254 size=700x117 on=G01
2026-12-03 14:18:11 UTC  CROP  P30 P30_c02.jpg scan_box=1202,276,1478,352 size=700x193 on=G01
2026-12-03 14:18:11 UTC  CROP  P17 P17_c02.jpg scan_box=659,1265,724,1316 size=700x549
2026-12-03 14:18:12 UTC  CROP  P11 P11_c02.jpg scan_box=428,887,567,929 size=700x212
2026-12-03 14:18:12 UTC  CROP  P22 P22_c02.jpg scan_box=832,1685,984,1760 size=700x345 on=page.jpg
2026-12-03 14:18:12 UTC  CROP  X01 X01_c01.jpg scan_box=462,129,548,189 size=700x488 on=G01
2026-12-03 14:18:12 UTC  CROP  X02 X02_c01.jpg scan_box=1057,1855,1175,1904 size=700x291 on=G06
2026-12-03 14:18:12 UTC  CROP  X03 X03_c01.jpg scan_box=971,212,1117,252 size=700x192 on=G01
2026-12-03 14:20:31 UTC  APPLY  places=27 changed=21 page_sha256=315ea628c846990bbeecf3f903c61d7d9a9e223e989d5da5801f9c4bc68aae40 answers_sha256=e366d05de14a6d9fd756648e431f98fe2d4742e9679fb83c20a97edc5ba9229b unknown_commands=0
2026-12-03 14:20:32 UTC  DONE  all conditions hold
```
