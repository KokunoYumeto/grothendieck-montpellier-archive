# How the run worked: Q100_04_100_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_04_100_021

Page: cote 100, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:43:00 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=20
2026-12-02 09:44:55 UTC  CROP  P01 P01_c01.jpg scan_box=508,23,910,109 size=700x150
2026-12-02 09:44:55 UTC  CROP  P02 P02_c01.jpg scan_box=866,157,943,212 size=700x500
2026-12-02 09:44:55 UTC  CROP  P03 P03_c01.jpg scan_box=1470,157,1684,227 size=700x229
2026-12-02 09:44:55 UTC  CROP  P04 P04_c01.jpg scan_box=376,256,825,382 size=700x196
2026-12-02 09:44:55 UTC  CROP  P05 P05_c01.jpg scan_box=382,830,527,940 size=700x531
2026-12-02 09:44:55 UTC  CROP  P06 P06_c01.jpg scan_box=628,839,719,929 size=700x692
2026-12-02 09:44:56 UTC  CROP  P07 P07_c01.jpg scan_box=694,832,827,923 size=700x479
2026-12-02 09:44:56 UTC  CROP  P08 P08_c01.jpg scan_box=736,720,819,820 size=581x700
2026-12-02 09:44:56 UTC  CROP  P09 P09_c01.jpg scan_box=822,713,911,818 size=593x700
2026-12-02 09:44:56 UTC  CROP  P10 P10_c01.jpg scan_box=1156,616,1470,727 size=700x247
2026-12-02 09:44:57 UTC  CROP  P11 P11_c01.jpg scan_box=1354,718,1439,792 size=700x609
2026-12-02 09:44:57 UTC  CROP  P13 P13_c01.jpg scan_box=1487,836,1727,925 size=700x260
2026-12-02 09:44:57 UTC  CROP  P14 P14_c01.jpg scan_box=1143,1010,1348,1090 size=700x273
2026-12-02 09:44:57 UTC  CROP  P16 P16_c01.jpg scan_box=815,1195,991,1259 size=700x255
2026-12-02 09:44:57 UTC  CROP  P17 P17_c01.jpg scan_box=1171,1138,1698,1216 size=700x104
2026-12-02 09:44:58 UTC  CROP  P18 P18_c01.jpg scan_box=1096,1225,1578,1315 size=700x131
2026-12-02 09:44:58 UTC  CROP  P19 P19_c01.jpg scan_box=1184,1307,1399,1373 size=700x215
2026-12-02 09:44:58 UTC  CROP  P20 P20_c01.jpg scan_box=882,1355,1705,1489 size=700x114
2026-12-02 09:44:58 UTC  CROP  P21 P21_c01.jpg scan_box=1211,1504,1328,1579 size=700x449
2026-12-02 09:44:58 UTC  CROP  P23 P23_c01.jpg scan_box=1342,1551,1552,1655 size=700x347
2026-12-02 09:44:58 UTC  CROP  P24 P24_c01.jpg scan_box=1085,1603,1573,1688 size=700x122
2026-12-02 09:46:27 UTC  CROP  P20 P20_c02.jpg scan_box=315,1456,871,1551 size=700x120
2026-12-02 09:46:28 UTC  CROP  X01 X01_c01.jpg scan_box=1332,1511,1446,1582 size=700x436 on=G04
2026-12-02 09:47:44 UTC  READINGS  places=22 letters=44 seen_sha256=38e3f949b840f8e5fb472ba6b9e2977d80e08dfee76a71391322d2ff4c4bfbac
2026-12-02 09:49:55 UTC  CROP  X02 X02_c01.jpg scan_box=382,838,463,934 size=591x700 on=G03
2026-12-02 09:49:56 UTC  CROP  P15 P15_c01.jpg scan_box=1455,1101,1643,1162 size=700x227
2026-12-02 09:49:56 UTC  CROP  P19 P19_c02.jpg scan_box=370,1440,490,1524 size=700x490
2026-12-02 09:52:16 UTC  APPLY  places=22 changed=18 page_sha256=2940ae6b3955f446e2415065a71f421a81ef8b3b1b57162af1e71cdee4d1305c answers_sha256=713dbae56e3bd477a227880d8ed7abfb5d347444deb043d02ff2df28d18a4fc0 unknown_commands=0
2026-12-02 09:52:16 UTC  DONE  all conditions hold
2026-12-02 09:57:33 UTC  APPLY  places=22 changed=18 page_sha256=2940ae6b3955f446e2415065a71f421a81ef8b3b1b57162af1e71cdee4d1305c answers_sha256=0ef2f7f6cc3f5a104b49e4569cf60f151196e8f45a72073c9e896ff65e741f3a unknown_commands=0
2026-12-02 09:57:33 UTC  DONE  all conditions hold
2026-12-02 10:00:45 UTC  DONE  all conditions hold
```
