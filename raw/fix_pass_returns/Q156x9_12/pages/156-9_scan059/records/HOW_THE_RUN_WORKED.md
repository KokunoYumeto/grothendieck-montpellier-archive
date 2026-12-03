# How the run worked: Q156x9_12_156-9_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_12_156-9_059

Page: cote 156-9, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 14:30:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:20:41 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=25
2026-12-03 14:22:31 UTC  CROP  P01 P01_c01.jpg scan_box=271,64,522,168 size=700x290
2026-12-03 14:22:32 UTC  CROP  P04 P04_c01.jpg scan_box=906,238,1106,348 size=700x385
2026-12-03 14:22:32 UTC  CROP  P04 P04_c02.jpg scan_box=283,339,685,443 size=700x181
2026-12-03 14:22:32 UTC  CROP  P05 P05_c01.jpg scan_box=1113,339,1440,427 size=700x188
2026-12-03 14:22:32 UTC  CROP  P06 P06_c01.jpg scan_box=496,493,768,577 size=700x216
2026-12-03 14:22:32 UTC  CROP  P08 P08_c01.jpg scan_box=432,592,558,701 size=700x606
2026-12-03 14:22:32 UTC  CROP  P09 P09_c01.jpg scan_box=296,686,485,782 size=700x356
2026-12-03 14:22:33 UTC  CROP  P09 P09_c02.jpg scan_box=490,671,1001,786 size=700x158
2026-12-03 14:22:33 UTC  CROP  P10 P10_c01.jpg scan_box=1079,669,1337,751 size=700x222
2026-12-03 14:22:33 UTC  CROP  P11 P11_c01.jpg scan_box=668,781,782,877 size=700x589
2026-12-03 14:22:33 UTC  CROP  P14 P14_c01.jpg scan_box=940,936,1330,1033 size=700x174
2026-12-03 14:22:33 UTC  CROP  P15 P15_c01.jpg scan_box=392,1070,498,1154 size=700x555
2026-12-03 14:22:33 UTC  CROP  P16 P16_c01.jpg scan_box=546,1190,818,1388 size=700x510
2026-12-03 14:22:34 UTC  CROP  P16 P16_c02.jpg scan_box=830,1179,1059,1453 size=585x700
2026-12-03 14:22:34 UTC  CROP  P16 P16_c03.jpg scan_box=1043,1181,1411,1339 size=700x301
2026-12-03 14:22:34 UTC  CROP  P17 P17_c01.jpg scan_box=1030,1476,1622,1593 size=700x138
2026-12-03 14:22:34 UTC  CROP  P18 P18_c01.jpg scan_box=242,1621,510,1703 size=700x214
2026-12-03 14:22:34 UTC  CROP  P19 P19_c01.jpg scan_box=522,1638,978,1759 size=700x186
2026-12-03 14:22:34 UTC  CROP  P19 P19_c02.jpg scan_box=1191,1621,1656,1743 size=700x184
2026-12-03 14:22:35 UTC  CROP  P20 P20_c01.jpg scan_box=553,1949,715,2048 size=700x428
2026-12-03 14:22:35 UTC  CROP  P21 P21_c01.jpg scan_box=836,1939,1046,2039 size=700x333
2026-12-03 14:22:35 UTC  CROP  P22 P22_c01.jpg scan_box=518,2051,916,2154 size=700x181
2026-12-03 14:22:35 UTC  CROP  P22 P22_c02.jpg scan_box=1071,2010,1277,2119 size=700x370
2026-12-03 14:22:35 UTC  CROP  P25 P25_c01.jpg scan_box=1250,2235,1609,2334 size=700x193
2026-12-03 14:22:35 UTC  CROP  P26 P26_c01.jpg scan_box=1058,2017,1378,2265 size=700x542 on=page.jpg
2026-12-03 14:22:35 UTC  CROP  P27 P27_c01.jpg scan_box=20,1767,313,2196 size=478x700 on=G05
2026-12-03 14:24:50 UTC  READINGS  places=20 letters=37 seen_sha256=d2f941cc2a85d69ed9f65630b24975b9dd6c8ea224a4e893a46bbb53f72a1318
2026-12-03 14:28:58 UTC  CROP  X01 X01_c01.jpg scan_box=1014,242,1110,349 size=628x700 on=G01
2026-12-03 14:28:58 UTC  CROP  X02 X02_c01.jpg scan_box=680,519,807,619 size=700x551 on=G02
2026-12-03 14:28:58 UTC  CROP  P07 P07_c01.jpg scan_box=717,535,804,618 size=700x668 on=G02
2026-12-03 14:28:58 UTC  CROP  X03 X03_c01.jpg scan_box=959,771,1087,858 size=700x476 on=G03
2026-12-03 14:28:59 UTC  CROP  P13 P13_c01.jpg scan_box=1006,778,1087,854 size=700x657 on=G03
2026-12-03 14:28:59 UTC  CROP  X04 X04_c01.jpg scan_box=777,2246,920,2339 size=700x455 on=G05
2026-12-03 14:28:59 UTC  CROP  P24 P24_c01.jpg scan_box=842,2253,924,2338 size=675x700 on=G05
2026-12-03 14:30:20 UTC  APPLY  places=20 changed=21 page_sha256=b04cf57eaaa1ce12998e1bf3c698951cf377418e77454ee452f4698fe5f33224 answers_sha256=e361a0ce2b592622a476e58b520bd78b04e025de5a2e75f1431862a6460b5d1c unknown_commands=0
2026-12-03 14:30:20 UTC  DONE  all conditions hold
```
