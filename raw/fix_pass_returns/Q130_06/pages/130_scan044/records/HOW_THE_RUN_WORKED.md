# How the run worked: Q130_06_130_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_06_130_044

Page: cote 130, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:17:39 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=24
2026-12-02 13:19:00 UTC  CROP  P06 P06_c01.jpg scan_box=800,399,1040,478 size=700x230
2026-12-02 13:19:00 UTC  CROP  P07 P07_c01.jpg scan_box=273,504,512,611 size=700x313
2026-12-02 13:19:00 UTC  CROP  P08 P08_c01.jpg scan_box=1264,493,1356,591 size=657x700
2026-12-02 13:19:00 UTC  CROP  P09 P09_c01.jpg scan_box=596,615,1306,728 size=700x111
2026-12-02 13:19:01 UTC  CROP  P11 P11_c01.jpg scan_box=1339,659,1559,768 size=700x347
2026-12-02 13:19:01 UTC  CROP  P12 P12_c01.jpg scan_box=1057,899,1290,1001 size=700x306
2026-12-02 13:19:01 UTC  CROP  P13 P13_c01.jpg scan_box=595,1187,834,1266 size=700x231
2026-12-02 13:19:01 UTC  CROP  P14 P14_c01.jpg scan_box=861,1099,1160,1246 size=700x344
2026-12-02 13:19:01 UTC  CROP  P15 P15_c01.jpg scan_box=564,1317,818,1404 size=700x240
2026-12-02 13:19:01 UTC  CROP  P16 P16_c01.jpg scan_box=992,1278,1115,1373 size=700x541
2026-12-02 13:19:01 UTC  CROP  P17 P17_c01.jpg scan_box=287,1431,423,1530 size=700x510
2026-12-02 13:19:02 UTC  CROP  P18 P18_c01.jpg scan_box=644,1411,778,1493 size=700x428
2026-12-02 13:19:02 UTC  CROP  P21 P21_c01.jpg scan_box=753,1716,1142,1822 size=700x191
2026-12-02 13:19:02 UTC  CROP  P22 P22_c01.jpg scan_box=652,1869,754,1951 size=700x563
2026-12-02 13:19:02 UTC  CROP  P10 P10_c01.jpg scan_box=787,720,1053,797 size=700x203
2026-12-02 13:21:20 UTC  READINGS  places=14 letters=27 seen_sha256=c715b8127c421a778effac9a5d4d74c9533a9f1fad153ab36e7ff74ba7fdc66b
2026-12-02 13:22:36 UTC  CROP  P21 P21_c02.jpg scan_box=1006,1723,1143,1822 size=700x506
2026-12-02 13:24:41 UTC  APPLY  places=14 changed=4 page_sha256=0d31087727a7826329228fad8494635420bebc85b85d1414bdd56910e8443eb4 answers_sha256=b0059577dc55794043d7201df257a4d2fbf0f7cb7612f8a3f99b6b2d6553e069 unknown_commands=0
2026-12-02 13:24:42 UTC  DONE  all conditions hold
2026-12-02 13:44:02 UTC  DONE  all conditions hold
```
