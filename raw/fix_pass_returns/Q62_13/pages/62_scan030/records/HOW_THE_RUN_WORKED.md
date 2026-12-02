# How the run worked: Q62_13_62_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_13_62_030

Page: cote 62, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:34 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=27
2026-12-02 12:47:41 UTC  CROP  P01 P01_c01.jpg scan_box=265,149,564,334 size=700x433
2026-12-02 12:47:42 UTC  CROP  P03 P03_c01.jpg scan_box=891,350,1387,449 size=700x140
2026-12-02 12:47:42 UTC  CROP  P05 P05_c01.jpg scan_box=808,466,1154,552 size=700x174
2026-12-02 12:47:42 UTC  CROP  P06 P06_c01.jpg scan_box=1531,464,1640,540 size=700x488
2026-12-02 12:47:42 UTC  CROP  P07 P07_c01.jpg scan_box=1029,565,1158,656 size=700x494
2026-12-02 12:47:43 UTC  CROP  P08 P08_c01.jpg scan_box=1169,659,1305,751 size=700x474
2026-12-02 12:47:43 UTC  CROP  P09 P09_c01.jpg scan_box=242,766,614,859 size=700x175
2026-12-02 12:47:43 UTC  CROP  P10 P10_c01.jpg scan_box=268,886,555,979 size=700x227
2026-12-02 12:47:43 UTC  CROP  P13 P13_c01.jpg scan_box=1440,1099,1561,1180 size=700x469
2026-12-02 12:47:44 UTC  CROP  P14 P14_c01.jpg scan_box=291,1201,655,1285 size=700x162
2026-12-02 12:47:44 UTC  CROP  P15 P15_c01.jpg scan_box=662,1251,831,1330 size=700x327
2026-12-02 12:47:44 UTC  CROP  P16 P16_c01.jpg scan_box=812,1228,880,1301 size=652x700
2026-12-02 12:47:45 UTC  CROP  P17 P17_c01.jpg scan_box=1331,1253,1458,1321 size=700x375
2026-12-02 12:47:45 UTC  CROP  P24 P24_c01.jpg scan_box=993,1910,1240,2013 size=700x292
2026-12-02 12:47:45 UTC  CROP  P28 P28_c01.jpg scan_box=19,99,298,351 size=700x632 on=page.jpg
2026-12-02 12:47:45 UTC  CROP  P28 P28_c02.jpg scan_box=30,255,309,516 size=700x655 on=page.jpg
2026-12-02 12:47:46 UTC  CROP  P29 P29_c01.jpg scan_box=26,1802,279,2135 size=532x700 on=page.jpg
2026-12-02 12:48:56 UTC  CROP  X01 X01_c01.jpg scan_box=480,767,608,855 size=700x481 on=G02
2026-12-02 12:48:56 UTC  CROP  P28 P28_c03.jpg scan_box=30,274,183,409 size=700x618 on=page.jpg
2026-12-02 12:48:56 UTC  CROP  P04 P04_c01.jpg scan_box=1180,344,1305,452 size=700x605
2026-12-02 12:50:00 UTC  READINGS  places=17 letters=32 seen_sha256=6f2a5f565ee267ddba5ff5d91e32cae6e794b691950c670b29ac2b21eb53ba80
2026-12-02 12:52:42 UTC  CROP  X02 X02_c01.jpg scan_box=1245,563,1486,652 size=700x259 on=G01
2026-12-02 12:55:18 UTC  APPLY  places=17 changed=14 page_sha256=1bd16ba066da1938528a9c81ba8d6a7f57383df32c9d79c50135f503bfe0b429 answers_sha256=42696540df3de87037c65f764d2797e225c972aca7ce2b0b9372a2c08e565210 unknown_commands=0
2026-12-02 12:55:18 UTC  DONE  all conditions hold
2026-12-02 13:07:42 UTC  APPLY  places=17 changed=14 page_sha256=1bd16ba066da1938528a9c81ba8d6a7f57383df32c9d79c50135f503bfe0b429 answers_sha256=2bf96d5211bf1a672dc0fcd156daa6fecad43a173381216c2a9e4faf471a57b7 unknown_commands=0
2026-12-02 13:07:42 UTC  DONE  all conditions hold
2026-12-02 13:11:24 UTC  DONE  all conditions hold
```
