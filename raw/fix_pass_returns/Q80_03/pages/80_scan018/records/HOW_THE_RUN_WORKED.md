# How the run worked: Q80_03_80_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_03_80_018

Page: cote 80, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:47 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=25
2026-12-02 11:52:21 UTC  CROP  P01 P01_c01.jpg scan_box=48,79,368,172 size=700x203
2026-12-02 11:52:21 UTC  CROP  P02 P02_c01.jpg scan_box=740,80,871,157 size=700x411
2026-12-02 11:52:21 UTC  CROP  P03 P03_c01.jpg scan_box=548,143,962,265 size=700x206
2026-12-02 11:52:21 UTC  CROP  P04 P04_c01.jpg scan_box=973,145,1329,263 size=700x232
2026-12-02 11:52:22 UTC  CROP  P06 P06_c01.jpg scan_box=885,243,1344,320 size=700x117
2026-12-02 11:52:22 UTC  CROP  P07 P07_c01.jpg scan_box=539,381,1018,530 size=700x218
2026-12-02 11:52:22 UTC  CROP  P07 P07_c02.jpg scan_box=674,540,1145,685 size=700x215
2026-12-02 11:52:22 UTC  CROP  P07 P07_c03.jpg scan_box=1268,420,1525,560 size=700x381
2026-12-02 11:52:23 UTC  CROP  P08 P08_c01.jpg scan_box=594,732,686,797 size=700x495
2026-12-02 11:52:23 UTC  CROP  P09 P09_c01.jpg scan_box=592,796,1254,874 size=700x82
2026-12-02 11:52:23 UTC  CROP  P10 P10_c01.jpg scan_box=416,972,520,1065 size=700x626
2026-12-02 11:52:23 UTC  CROP  P11 P11_c01.jpg scan_box=1222,969,1294,1054 size=593x700
2026-12-02 11:52:24 UTC  CROP  P12 P12_c01.jpg scan_box=687,1043,962,1213 size=700x433
2026-12-02 11:52:24 UTC  CROP  P13 P13_c01.jpg scan_box=1042,1057,1169,1138 size=700x446
2026-12-02 11:52:24 UTC  CROP  P14 P14_c01.jpg scan_box=1162,1064,1508,1137 size=700x148
2026-12-02 11:52:24 UTC  CROP  P15 P15_c01.jpg scan_box=1607,1076,1665,1165 size=456x700
2026-12-02 11:52:24 UTC  CROP  P16 P16_c01.jpg scan_box=599,1232,853,1321 size=700x245
2026-12-02 11:52:25 UTC  CROP  P17 P17_c01.jpg scan_box=1311,1234,1665,1326 size=700x182
2026-12-02 11:52:25 UTC  CROP  P18 P18_c01.jpg scan_box=790,1313,1109,1454 size=700x309
2026-12-02 11:52:25 UTC  CROP  P19 P19_c01.jpg scan_box=249,1448,659,1525 size=700x131
2026-12-02 11:52:25 UTC  CROP  P21 P21_c01.jpg scan_box=1121,1616,1291,1703 size=700x358
2026-12-02 11:52:26 UTC  CROP  P22 P22_c01.jpg scan_box=624,1741,782,1844 size=700x456
2026-12-02 11:52:26 UTC  CROP  P23 P23_c01.jpg scan_box=254,1836,864,1937 size=700x116
2026-12-02 11:52:26 UTC  CROP  P24 P24_c01.jpg scan_box=627,1932,1046,2046 size=700x190
2026-12-02 11:52:26 UTC  CROP  P26 P26_c01.jpg scan_box=15,35,440,448 size=700x680 on=page.jpg
2026-12-02 11:53:48 UTC  CROP  P06 P06_c02.jpg scan_box=1184,254,1310,311 size=700x317 on=G01
2026-12-02 11:53:49 UTC  CROP  P07 P07_c04.jpg scan_box=889,598,1136,687 size=700x252 on=G02
2026-12-02 11:55:20 UTC  READINGS  places=23 letters=44 seen_sha256=6353373b3f7f74c571a006d4ba2f9b17facf81037a5355ba6bcca43742bcd3d5
2026-12-02 12:00:24 UTC  APPLY  places=23 changed=10 page_sha256=883e809b6daacf24ffcde02815585cf40ddf72651cdb3eb58c3a6cb6c4e84ab5 answers_sha256=d46dc7b67d9e1f231bb4f0eb2e7a9f56f2226f3689340d27b2e249c45af3afd4 unknown_commands=0
2026-12-02 12:00:24 UTC  DONE  all conditions hold
2026-12-02 12:10:53 UTC  DONE  all conditions hold
```
