# How the run worked: P79_13_79_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_13_79_186

Page: cote 79, scan 186. Written by tools/done.py from out/progress.log, 2026-12-02 08:17:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:09:55 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-02 08:11:10 UTC  CROP  P01 P01_c01.jpg scan_box=466,122,703,235 size=700x334
2026-12-02 08:11:10 UTC  CROP  P01 P01_c02.jpg scan_box=714,106,1085,240 size=700x253
2026-12-02 08:11:10 UTC  CROP  P02 P02_c01.jpg scan_box=495,288,838,394 size=700x216
2026-12-02 08:11:10 UTC  CROP  P03 P03_c01.jpg scan_box=899,275,1150,475 size=700x558
2026-12-02 08:11:10 UTC  CROP  P04 P04_c01.jpg scan_box=916,533,1113,660 size=700x451
2026-12-02 08:11:10 UTC  CROP  P05 P05_c01.jpg scan_box=1023,729,1152,848 size=700x646
2026-12-02 08:11:11 UTC  CROP  P07 P07_c01.jpg scan_box=1286,947,1570,1061 size=700x281
2026-12-02 08:11:11 UTC  CROP  P09 P09_c01.jpg scan_box=1089,1205,1194,1281 size=700x507
2026-12-02 08:11:11 UTC  CROP  P10 P10_c01.jpg scan_box=1373,1173,1637,1273 size=700x265 on=G03
2026-12-02 08:11:11 UTC  CROP  P11 P11_c01.jpg scan_box=1064,1317,1163,1386 size=700x488
2026-12-02 08:11:11 UTC  CROP  P12 P12_c01.jpg scan_box=823,1383,1045,1516 size=700x419
2026-12-02 08:11:11 UTC  CROP  P12 P12_c02.jpg scan_box=1238,1333,1623,1453 size=700x218
2026-12-02 08:11:11 UTC  CROP  P13 P13_c01.jpg scan_box=721,1511,819,1588 size=700x550
2026-12-02 08:11:12 UTC  CROP  P15 P15_c01.jpg scan_box=905,1561,1165,1688 size=700x342
2026-12-02 08:11:12 UTC  CROP  P16 P16_c01.jpg scan_box=1061,1682,1153,1780 size=657x700
2026-12-02 08:11:12 UTC  CROP  P19 P19_c01.jpg scan_box=563,1892,915,2016 size=700x247
2026-12-02 08:11:12 UTC  CROP  P20 P20_c01.jpg scan_box=519,2031,733,2127 size=700x314
2026-12-02 08:11:12 UTC  CROP  P20 P20_c02.jpg scan_box=830,2088,1203,2193 size=700x197
2026-12-02 08:11:12 UTC  CROP  P20 P20_c03.jpg scan_box=1241,1947,1668,2171 size=700x367
2026-12-02 08:11:13 UTC  CROP  P21 P21_c01.jpg scan_box=761,2202,915,2297 size=700x432
2026-12-02 08:11:13 UTC  CROP  P22 P22_c01.jpg scan_box=921,2205,1164,2294 size=700x256
2026-12-02 08:12:36 UTC  READINGS  places=17 letters=31 seen_sha256=5c809296e691164daca1fd642b2a362c63c1b45b9062aa8b70ab60c594276244
2026-12-02 08:15:41 UTC  APPLY  places=17 changed=8 page_sha256=b97507b05b545591ca43f058df526b581bd2efeec678569e96caea71d4a71697 answers_sha256=0915548a707e525304f9a429516fa72aa8b22013f22f5fd8fd447c3d421eb70f unknown_commands=0
2026-12-02 08:15:41 UTC  DONE-NOT-YET  2 missing
2026-12-02 08:16:25 UTC  CROP  X01 X01_c01.jpg scan_box=550,1183,678,1247 size=700x350 on=G02
2026-12-02 08:16:25 UTC  CROP  X02 X02_c01.jpg scan_box=412,1289,508,1354 size=700x474 on=G02
2026-12-02 08:17:41 UTC  APPLY  places=17 changed=8 page_sha256=b97507b05b545591ca43f058df526b581bd2efeec678569e96caea71d4a71697 answers_sha256=0915548a707e525304f9a429516fa72aa8b22013f22f5fd8fd447c3d421eb70f unknown_commands=0
2026-12-02 08:17:41 UTC  DONE  all conditions hold
```
