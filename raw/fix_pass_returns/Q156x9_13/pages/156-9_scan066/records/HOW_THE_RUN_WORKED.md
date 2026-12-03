# How the run worked: Q156x9_13_156-9_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_13_156-9_066

Page: cote 156-9, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:52 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=22
2026-12-03 14:59:00 UTC  CROP  P01 P01_c01.jpg scan_box=946,121,1221,199 size=700x199
2026-12-03 14:59:00 UTC  CROP  P02 P02_c01.jpg scan_box=1403,111,1664,214 size=700x276
2026-12-03 14:59:00 UTC  CROP  P03 P03_c01.jpg scan_box=366,212,502,285 size=700x376
2026-12-03 14:59:00 UTC  CROP  P04 P04_c01.jpg scan_box=1056,309,1554,399 size=700x127
2026-12-03 14:59:01 UTC  CROP  P05 P05_c01.jpg scan_box=384,425,469,490 size=700x535
2026-12-03 14:59:01 UTC  CROP  P06 P06_c01.jpg scan_box=603,413,659,477 size=612x700
2026-12-03 14:59:01 UTC  CROP  P07 P07_c01.jpg scan_box=470,691,680,807 size=700x387
2026-12-03 14:59:01 UTC  CROP  P08 P08_c01.jpg scan_box=262,853,344,910 size=700x487
2026-12-03 14:59:02 UTC  CROP  P09 P09_c01.jpg scan_box=627,903,795,994 size=700x379
2026-12-03 14:59:02 UTC  CROP  P11 P11_c01.jpg scan_box=727,1242,1052,1343 size=700x218
2026-12-03 14:59:02 UTC  CROP  P11 P11_c02.jpg scan_box=1129,1245,1384,1349 size=700x285
2026-12-03 14:59:02 UTC  CROP  P14 P14_c01.jpg scan_box=446,1439,725,1548 size=700x273
2026-12-03 14:59:02 UTC  CROP  P14 P14_c02.jpg scan_box=717,1438,1135,1548 size=700x184
2026-12-03 14:59:03 UTC  CROP  P16 P16_c01.jpg scan_box=436,1641,526,1735 size=670x700
2026-12-03 14:59:03 UTC  CROP  P17 P17_c01.jpg scan_box=567,1732,917,1837 size=700x210
2026-12-03 14:59:03 UTC  CROP  P18 P18_c01.jpg scan_box=1448,1826,1650,1906 size=700x277
2026-12-03 14:59:03 UTC  CROP  P19 P19_c01.jpg scan_box=427,1920,580,1998 size=700x357
2026-12-03 14:59:03 UTC  CROP  P21 P21_c01.jpg scan_box=420,2004,713,2107 size=700x246
2026-12-03 14:59:04 UTC  CROP  P21 P21_c02.jpg scan_box=808,2099,1411,2213 size=700x132
2026-12-03 14:59:04 UTC  CROP  P22 P22_c01.jpg scan_box=579,2229,959,2331 size=700x188
2026-12-03 14:59:04 UTC  CROP  P23 P23_c01.jpg scan_box=22,1420,348,1669 size=700x535 on=G04
2026-12-03 14:59:04 UTC  CROP  P23 P23_c02.jpg scan_box=22,1544,273,1769 size=700x627 on=G04
2026-12-03 15:00:07 UTC  CROP  P23 P23_c03.jpg scan_box=16,1393,375,1778 size=653x700 on=G04
2026-12-03 15:00:08 UTC  CROP  P11 P11_c03.jpg scan_box=448,1240,674,1345 size=700x325
2026-12-03 15:00:08 UTC  CROP  P21 P21_c03.jpg scan_box=966,2004,1475,2102 size=700x135
2026-12-03 15:01:39 UTC  READINGS  places=19 letters=35 seen_sha256=6125e91a57dbdd375c64176469588b97a6908b9ce6783b4eb53495a39286d9b8
2026-12-03 15:02:52 UTC  CROP  X02 X02_c01.jpg scan_box=1066,525,1273,571 size=700x156 on=G02
2026-12-03 15:02:52 UTC  CROP  X01 X01_c01.jpg scan_box=1281,1820,1444,1899 size=700x339 on=G04
2026-12-03 15:07:56 UTC  APPLY  places=19 changed=13 page_sha256=c7717e3acb34231e49557485387608c34bcd9d5a8e915b5440f2169636bbf83c answers_sha256=e57fad3083d6606503f096052479b79a99cbb054d507b4ef4d108a452d6a2d63 unknown_commands=0
2026-12-03 15:07:56 UTC  DONE  all conditions hold
2026-12-03 15:08:57 UTC  APPLY  places=19 changed=13 page_sha256=c7717e3acb34231e49557485387608c34bcd9d5a8e915b5440f2169636bbf83c answers_sha256=886d9337f10ba1b04b67d57700766fba70c5a856324692761194a046db9ba308 unknown_commands=0
2026-12-03 15:08:57 UTC  DONE  all conditions hold
2026-12-03 15:09:17 UTC  DONE  all conditions hold
```
