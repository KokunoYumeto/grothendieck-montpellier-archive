# How the run worked: Q41_02_41_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_02_41_010

Page: cote 41, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:11 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=25
2026-12-02 08:30:14 UTC  CROP  P02 P02_c01.jpg scan_box=818,69,926,121 size=700x337
2026-12-02 08:30:14 UTC  CROP  P03 P03_c01.jpg scan_box=1094,36,1480,129 size=700x169
2026-12-02 08:30:14 UTC  CROP  P04 P04_c01.jpg scan_box=961,152,1152,221 size=700x253
2026-12-02 08:30:15 UTC  CROP  P05 P05_c01.jpg scan_box=1298,144,1451,237 size=700x425
2026-12-02 08:30:15 UTC  CROP  P06 P06_c01.jpg scan_box=323,258,544,315 size=700x181
2026-12-02 08:30:15 UTC  CROP  P07 P07_c01.jpg scan_box=695,311,918,397 size=700x270
2026-12-02 08:30:15 UTC  CROP  P08 P08_c01.jpg scan_box=1047,325,1238,414 size=700x326
2026-12-02 08:30:15 UTC  CROP  P08 P08_c02.jpg scan_box=1235,295,1504,349 size=700x141
2026-12-02 08:30:15 UTC  CROP  P09 P09_c01.jpg scan_box=1267,349,1360,400 size=700x384
2026-12-02 08:30:15 UTC  CROP  P11 P11_c01.jpg scan_box=1397,546,1634,638 size=700x272
2026-12-02 08:30:16 UTC  CROP  P12 P12_c01.jpg scan_box=526,667,629,729 size=700x421
2026-12-02 08:30:16 UTC  CROP  P14 P14_c01.jpg scan_box=1034,733,1279,807 size=700x211
2026-12-02 08:30:16 UTC  CROP  P15 P15_c01.jpg scan_box=499,834,666,899 size=700x272
2026-12-02 08:30:16 UTC  CROP  P16 P16_c01.jpg scan_box=855,785,1387,909 size=700x163
2026-12-02 08:30:16 UTC  CROP  P17 P17_c01.jpg scan_box=606,914,790,1027 size=700x430
2026-12-02 08:30:16 UTC  CROP  P18 P18_c01.jpg scan_box=885,914,1086,1011 size=700x338
2026-12-02 08:30:16 UTC  CROP  P19 P19_c01.jpg scan_box=663,1019,742,1095 size=700x673
2026-12-02 08:30:17 UTC  CROP  P20 P20_c01.jpg scan_box=431,1104,612,1205 size=700x391 on=G04
2026-12-02 08:30:17 UTC  CROP  P21 P21_c01.jpg scan_box=967,1090,1143,1192 size=700x406
2026-12-02 08:30:17 UTC  CROP  P22 P22_c01.jpg scan_box=740,1404,1300,1474 size=700x88
2026-12-02 08:30:17 UTC  CROP  P23 P23_c01.jpg scan_box=793,1494,881,1610 size=531x700
2026-12-02 08:30:17 UTC  CROP  P24 P24_c01.jpg scan_box=437,1677,619,1780 size=700x396
2026-12-02 08:30:17 UTC  CROP  P25 P25_c01.jpg scan_box=551,1887,791,1967 size=700x233
2026-12-02 08:31:27 UTC  READINGS  places=23 letters=46 seen_sha256=413b60043a727aaabedc8087b3895cbbbd0129887b421ba51c1be53f9600ce5e
2026-12-02 08:33:43 UTC  APPLY  places=23 changed=6 page_sha256=175b0f37703c8d66f3dcf71a66978b45c418ad6d5675953e69722cdabde58041 answers_sha256=60175b5c8f1d69c33030bb284b8124e66b9d7ec6a353e0edd5cf6251fa55d73a unknown_commands=0
2026-12-02 08:33:43 UTC  DONE  all conditions hold
2026-12-02 09:01:44 UTC  DONE  all conditions hold
```
