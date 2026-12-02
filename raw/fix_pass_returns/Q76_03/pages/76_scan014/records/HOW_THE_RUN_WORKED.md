# How the run worked: Q76_03_76_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_03_76_014

Page: cote 76, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 10:02:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:38 UTC  PLACES  places=31 pictures=4 his=0 placed_by_map=39
2026-12-02 09:28:19 UTC  CROP  P01 P01_c01.jpg scan_box=178,57,321,120 size=700x308
2026-12-02 09:28:19 UTC  CROP  P03 P03_c01.jpg scan_box=857,115,941,190 size=700x625
2026-12-02 09:28:20 UTC  CROP  P04 P04_c01.jpg scan_box=1353,123,1493,197 size=700x370
2026-12-02 09:28:20 UTC  CROP  P05 P05_c01.jpg scan_box=1348,187,1553,250 size=700x215
2026-12-02 09:28:20 UTC  CROP  P08 P08_c01.jpg scan_box=490,235,552,283 size=700x542
2026-12-02 09:28:20 UTC  CROP  P09 P09_c01.jpg scan_box=932,240,1119,304 size=700x240
2026-12-02 09:28:20 UTC  CROP  P10 P10_c01.jpg scan_box=1106,246,1180,312 size=700x624
2026-12-02 09:28:20 UTC  CROP  P11 P11_c01.jpg scan_box=1039,308,1291,365 size=700x158
2026-12-02 09:28:21 UTC  CROP  P14 P14_c01.jpg scan_box=582,382,697,467 size=700x517
2026-12-02 09:28:21 UTC  CROP  P16 P16_c01.jpg scan_box=1264,418,1529,481 size=700x166
2026-12-02 09:28:21 UTC  CROP  P17 P17_c01.jpg scan_box=1473,479,1619,534 size=700x264
2026-12-02 09:28:21 UTC  CROP  P18 P18_c01.jpg scan_box=1397,591,1587,646 size=700x203
2026-12-02 09:28:21 UTC  CROP  P20 P20_c01.jpg scan_box=798,583,1241,654 size=700x112
2026-12-02 09:28:21 UTC  CROP  P21 P21_c01.jpg scan_box=858,636,1127,700 size=700x167
2026-12-02 09:28:22 UTC  CROP  P22 P22_c01.jpg scan_box=1089,640,1341,704 size=700x178
2026-12-02 09:28:22 UTC  CROP  P23 P23_c01.jpg scan_box=1241,685,1343,748 size=700x432
2026-12-02 09:28:22 UTC  CROP  P24 P24_c01.jpg scan_box=1332,681,1589,745 size=700x174 on=G02
2026-12-02 09:28:22 UTC  CROP  P26 P26_c01.jpg scan_box=133,689,405,863 size=700x448
2026-12-02 09:28:22 UTC  CROP  P27 P27_c01.jpg scan_box=800,823,927,880 size=700x314
2026-12-02 09:28:22 UTC  CROP  P28 P28_c01.jpg scan_box=1430,820,1660,894 size=700x225
2026-12-02 09:28:23 UTC  CROP  P30 P30_c01.jpg scan_box=839,1000,951,1067 size=700x419
2026-12-02 09:28:23 UTC  CROP  P32 P32_c01.jpg scan_box=1522,986,1629,1084 size=700x641
2026-12-02 09:28:23 UTC  CROP  P33 P33_c01.jpg scan_box=1427,1085,1647,1152 size=700x213
2026-12-02 09:28:23 UTC  CROP  P34 P34_c01.jpg scan_box=534,1088,723,1157 size=700x256
2026-12-02 09:28:23 UTC  CROP  P35 P35_c01.jpg scan_box=682,1177,784,1251 size=700x508
2026-12-02 09:28:23 UTC  CROP  P36 P36_c01.jpg scan_box=862,1164,1123,1243 size=700x212
2026-12-02 09:28:24 UTC  CROP  P37 P37_c01.jpg scan_box=1135,1181,1187,1241 size=607x700
2026-12-02 09:28:24 UTC  CROP  P39 P39_c01.jpg scan_box=938,1233,1231,1302 size=700x165
2026-12-02 09:29:22 UTC  CROP  P30 P30_c02.jpg scan_box=641,1003,739,1079 size=700x543
2026-12-02 09:29:22 UTC  CROP  P03 P03_c02.jpg scan_box=935,94,1177,188 size=700x272
2026-12-02 09:29:22 UTC  CROP  P28 P28_c02.jpg scan_box=1164,827,1317,893 size=700x302
2026-12-02 09:29:22 UTC  CROP  P27 P27_c02.jpg scan_box=746,822,928,880 size=700x223
2026-12-02 09:30:26 UTC  READINGS  places=31 letters=61 seen_sha256=aa7c7c91fcfffefe83f5ca1f62b1a78aaa78bc320ff9d91879669cc10359543b
2026-12-02 09:31:41 UTC  CROP  P20 P20_c02.jpg scan_box=797,589,1024,648 size=700x182
2026-12-02 09:31:41 UTC  CROP  P22 P22_c02.jpg scan_box=1015,626,1161,682 size=700x268
2026-12-02 09:31:41 UTC  CROP  P12 P12_c01.jpg scan_box=991,352,1225,416 size=700x191 on=G01
2026-12-02 09:33:12 UTC  CROP  P39 P39_c02.jpg scan_box=1144,1235,1332,1300 size=700x242
2026-12-02 09:33:12 UTC  CROP  P16 P16_c02.jpg scan_box=1264,420,1364,484 size=700x448
2026-12-02 09:35:31 UTC  APPLY  places=31 changed=11 page_sha256=a032c3e6e4e1052a479616f408c44f80cf23eadf69d7353955933576ed644788 answers_sha256=2eb78d15aa1cf7a57170683fb7a5de047c5bc00ed019ee351bdb7ca9e9be21c2 unknown_commands=0
2026-12-02 09:35:31 UTC  DONE  all conditions hold
2026-12-02 10:02:52 UTC  DONE  all conditions hold
```
