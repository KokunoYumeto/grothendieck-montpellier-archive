# How the run worked: Q22_02_22_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_02_22_015

Page: cote 22, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 11 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:14 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=27
2026-12-02 11:57:09 UTC  CROP  P01 P01_c01.jpg scan_box=1060,126,1532,266 size=700x208
2026-12-02 11:57:10 UTC  CROP  P03 P03_c01.jpg scan_box=844,333,903,403 size=590x700
2026-12-02 11:57:10 UTC  CROP  P04 P04_c01.jpg scan_box=1009,327,1402,408 size=700x144
2026-12-02 11:57:10 UTC  CROP  P05 P05_c01.jpg scan_box=1440,355,1545,413 size=700x387
2026-12-02 11:57:10 UTC  CROP  P10 P10_c01.jpg scan_box=702,457,848,512 size=700x264
2026-12-02 11:57:10 UTC  CROP  P11 P11_c01.jpg scan_box=815,466,1248,610 size=700x233
2026-12-02 11:57:10 UTC  CROP  P12 P12_c01.jpg scan_box=571,584,637,636 size=700x552
2026-12-02 11:57:11 UTC  CROP  P13 P13_c01.jpg scan_box=736,570,802,637 size=690x700
2026-12-02 11:57:11 UTC  CROP  P14 P14_c01.jpg scan_box=1340,627,1674,708 size=700x170
2026-12-02 11:57:11 UTC  CROP  P15 P15_c01.jpg scan_box=403,720,484,772 size=700x449
2026-12-02 11:57:11 UTC  CROP  P16 P16_c01.jpg scan_box=247,761,443,835 size=700x264
2026-12-02 11:57:11 UTC  CROP  P22 P22_c01.jpg scan_box=1400,1189,1524,1272 size=700x469
2026-12-02 11:57:11 UTC  CROP  P25 P25_c01.jpg scan_box=1093,1423,1279,1485 size=700x233
2026-12-02 11:57:12 UTC  CROP  P26 P26_c01.jpg scan_box=566,1553,1188,1621 size=700x77
2026-12-02 11:57:12 UTC  CROP  P26 P26_c02.jpg scan_box=1104,1605,1677,1697 size=700x112
2026-12-02 11:57:12 UTC  CROP  P27 P27_c01.jpg scan_box=702,1725,800,1797 size=700x514
2026-12-02 11:57:12 UTC  CROP  P27 P27_c02.jpg scan_box=1469,2049,1668,2151 size=700x359
2026-12-02 11:59:41 UTC  READINGS  places=15 letters=30 seen_sha256=e30219a8a19eab05da8d9e0c3d268ce4768a2f1b15cdc15b15e7f3c1313cbf67
2026-12-02 12:02:34 UTC  CROP  X01 X01_c01.jpg scan_box=1104,1354,1178,1412 size=700x549 on=G05
2026-12-02 12:02:34 UTC  CROP  X02 X02_c01.jpg scan_box=170,1927,210,2066 size=201x700 on=G07
2026-12-02 12:06:18 UTC  APPLY  places=15 changed=8 page_sha256=e297c56de65192f7dbd4e8b2f1816200d7bbce0076b7007bd9e5a885fdc12702 answers_sha256=3b744aafcbee0e4613c29e96cf6b8acce8d5d88c4ac897eb47b50e75f575e901 unknown_commands=0
2026-12-02 12:06:18 UTC  DONE  all conditions hold
2026-12-02 12:08:12 UTC  DONE  all conditions hold
2026-12-02 12:09:31 UTC  DONE  all conditions hold
```
