# How the run worked: Q122_03_122_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_03_122_032

Page: cote 122, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:04:02 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=13
2026-12-02 12:11:52 UTC  CROP  P01 P01_c01.jpg scan_box=311,120,932,295 size=700x197
2026-12-02 12:11:52 UTC  CROP  P02 P02_c01.jpg scan_box=1183,314,1375,405 size=700x332
2026-12-02 12:11:53 UTC  CROP  P02 P02_c02.jpg scan_box=1100,435,1269,502 size=700x278
2026-12-02 12:11:53 UTC  CROP  P03 P03_c01.jpg scan_box=425,504,572,574 size=700x333
2026-12-02 12:11:53 UTC  CROP  P04 P04_c01.jpg scan_box=1225,523,1405,597 size=700x288
2026-12-02 12:11:53 UTC  CROP  P06 P06_c01.jpg scan_box=596,590,690,661 size=700x529
2026-12-02 12:11:53 UTC  CROP  P07 P07_c01.jpg scan_box=800,595,914,667 size=700x442
2026-12-02 12:11:54 UTC  CROP  P08 P08_c01.jpg scan_box=838,709,1120,940 size=700x573
2026-12-02 12:11:54 UTC  CROP  P08 P08_c02.jpg scan_box=1493,709,1711,822 size=700x363
2026-12-02 12:11:54 UTC  CROP  P08 P08_c03.jpg scan_box=1343,813,1566,946 size=700x417
2026-12-02 12:11:54 UTC  CROP  P09 P09_c01.jpg scan_box=999,993,1106,1072 size=700x517
2026-12-02 12:11:55 UTC  CROP  P11 P11_c01.jpg scan_box=1085,1174,1229,1254 size=700x389
2026-12-02 12:11:55 UTC  CROP  P12 P12_c01.jpg scan_box=1334,1161,1683,1266 size=700x211
2026-12-02 12:11:55 UTC  CROP  P13 P13_c01.jpg scan_box=442,1377,704,1589 size=700x566
2026-12-02 12:11:55 UTC  CROP  P13 P13_c02.jpg scan_box=1174,1365,1388,1587 size=675x700
2026-12-02 12:11:56 UTC  CROP  P14 P14_c01.jpg scan_box=106,366,324,437 size=700x228 on=G01
2026-12-02 12:14:07 UTC  READINGS  places=14 letters=25 seen_sha256=1eff2d5c70683ee0a079ad3d7dc112abcce77a6ac71d9d9a8e980a8a297dc688
2026-12-02 12:15:11 UTC  CROP  P18 P18_c01.jpg scan_box=100,358,334,456 size=700x293 on=G01
2026-12-02 12:15:11 UTC  CROP  X01 X01_c01.jpg scan_box=1540,328,1718,407 size=700x311 on=G01
2026-12-02 12:15:12 UTC  CROP  P16 P16_c01.jpg scan_box=1163,386,1553,457 size=700x127 on=G01
2026-12-02 12:21:20 UTC  APPLY  places=14 changed=8 page_sha256=663181c5c80fb13250b5a4a08f27b41aee283dbf9fa1781a966d2856ef738c9c answers_sha256=e30dfe757cca68dc9d2ba94a23cad51ed2604d679e6053f6679dd1e4af1d0d6c unknown_commands=1
2026-12-02 12:21:20 UTC  DONE  all conditions hold
2026-12-02 12:21:45 UTC  APPLY  places=14 changed=8 page_sha256=a3c0a8d7c464724393b5659f52fc45ea0d2bf07c29a136bb55c63f4d9da87ab5 answers_sha256=61912df74574a73cb7ad61283bae443d21af7586f52264bec9a1ea5deffeb163 unknown_commands=0
2026-12-02 12:21:45 UTC  DONE  all conditions hold
2026-12-02 12:25:25 UTC  DONE  all conditions hold
```
