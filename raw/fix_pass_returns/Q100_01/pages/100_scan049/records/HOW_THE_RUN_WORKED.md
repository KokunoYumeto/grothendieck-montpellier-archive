# How the run worked: Q100_01_100_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_01_100_049

Page: cote 100, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:30 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=48
2026-12-02 12:47:57 UTC  CROP  P09 P09_c01.jpg scan_box=941,771,1024,838 size=700x565
2026-12-02 12:47:58 UTC  CROP  P13 P13_c01.jpg scan_box=1543,897,1615,952 size=700x535
2026-12-02 12:47:58 UTC  CROP  P17 P17_c01.jpg scan_box=1108,945,1332,1030 size=700x266
2026-12-02 12:47:58 UTC  CROP  P24 P24_c01.jpg scan_box=1321,1175,1367,1230 size=585x700
2026-12-02 12:47:58 UTC  CROP  P30 P30_c01.jpg scan_box=24,1441,137,1546 size=700x650
2026-12-02 12:47:58 UTC  CROP  P36 P36_c01.jpg scan_box=687,1508,783,1591 size=700x605
2026-12-02 12:47:59 UTC  CROP  P37 P37_c01.jpg scan_box=881,1497,1036,1570 size=700x330
2026-12-02 12:47:59 UTC  CROP  P38 P38_c01.jpg scan_box=227,1590,524,1651 size=700x144
2026-12-02 12:47:59 UTC  CROP  P50 P50_c01.jpg scan_box=839,34,1218,206 size=700x318 on=page.jpg
2026-12-02 12:48:00 UTC  CROP  P51 P51_c01.jpg scan_box=19,923,286,1064 size=700x370 on=page.jpg
2026-12-02 12:48:00 UTC  CROP  P52 P52_c01.jpg scan_box=11,1327,279,1629 size=621x700 on=page.jpg
2026-12-02 12:49:20 UTC  READINGS  places=13 letters=25 seen_sha256=cc763f884dec9f518fc1adde113ff47ef9194ec2d0dcc2c1c441ccbef4951cfa
2026-12-02 12:50:27 UTC  CROP  P50 P50_c02.jpg scan_box=919,91,1176,168 size=700x210 on=page.jpg
2026-12-02 12:50:27 UTC  CROP  P51 P51_c02.jpg scan_box=19,938,240,1091 size=700x485 on=page.jpg
2026-12-02 12:52:47 UTC  APPLY  places=13 changed=5 page_sha256=8aa165cac10e8243c147cb6456aca4599115f988c26d402c6c43bc62934486a7 answers_sha256=afa0cb81ff2731504f708368756d3a86c56f726d68293cf89b0362a2a2bd1491 unknown_commands=1
2026-12-02 12:52:47 UTC  DONE  all conditions hold
2026-12-02 12:53:55 UTC  APPLY  places=13 changed=5 page_sha256=b7650f09f87552d9fc0fe775975701d729b311e3c6348520224962f757d1b5b6 answers_sha256=084c95c9ce3159f66012db861f7ed3cd67317aa93c0cd5808de237af73c14caa unknown_commands=0
2026-12-02 12:53:55 UTC  DONE  all conditions hold
2026-12-02 13:18:10 UTC  APPLY  places=13 changed=5 page_sha256=b7650f09f87552d9fc0fe775975701d729b311e3c6348520224962f757d1b5b6 answers_sha256=2e0bef1972729cfa28a4854e36256968b5b172e33bf624cb1005291ec678f50e unknown_commands=0
2026-12-02 13:18:11 UTC  DONE  all conditions hold
2026-12-02 13:18:41 UTC  DONE  all conditions hold
```
