# How the run worked: Q93_03_93_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_03_93_149

Page: cote 93, scan 149. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:13 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=20
2026-12-02 12:29:42 UTC  CROP  P01 P01_c01.jpg scan_box=268,70,609,151 size=700x166
2026-12-02 12:29:42 UTC  CROP  P02 P02_c01.jpg scan_box=1047,62,1161,134 size=700x442
2026-12-02 12:29:43 UTC  CROP  P04 P04_c01.jpg scan_box=923,134,1081,226 size=700x408
2026-12-02 12:29:44 UTC  CROP  P04 P04_c02.jpg scan_box=1241,127,1384,228 size=700x494
2026-12-02 12:29:44 UTC  CROP  P05 P05_c01.jpg scan_box=368,193,461,262 size=700x519
2026-12-02 12:29:45 UTC  CROP  P06 P06_c01.jpg scan_box=1268,245,1473,332 size=700x297
2026-12-02 12:29:45 UTC  CROP  P07 P07_c01.jpg scan_box=732,402,1022,474 size=700x174 on=G02
2026-12-02 12:29:45 UTC  CROP  P09 P09_c01.jpg scan_box=772,468,1155,548 size=700x146
2026-12-02 12:29:46 UTC  CROP  P10 P10_c01.jpg scan_box=496,734,604,802 size=700x441
2026-12-02 12:29:46 UTC  CROP  P11 P11_c01.jpg scan_box=855,808,1118,907 size=700x263
2026-12-02 12:29:46 UTC  CROP  P12 P12_c01.jpg scan_box=230,945,345,1027 size=700x499
2026-12-02 12:29:47 UTC  CROP  P13 P13_c01.jpg scan_box=633,929,727,1010 size=700x603
2026-12-02 12:29:47 UTC  CROP  P15 P15_c01.jpg scan_box=422,1129,518,1212 size=700x605
2026-12-02 12:29:47 UTC  CROP  P17 P17_c01.jpg scan_box=784,1145,1073,1254 size=700x264 on=G04
2026-12-02 12:29:47 UTC  CROP  P17 P17_c02.jpg scan_box=1166,1299,1432,1414 size=700x303
2026-12-02 12:29:48 UTC  CROP  P18 P18_c01.jpg scan_box=454,1520,674,1602 size=700x261 on=G07
2026-12-02 12:29:48 UTC  CROP  P18 P18_c02.jpg scan_box=761,1485,1142,1584 size=700x182 on=G07
2026-12-02 12:29:48 UTC  CROP  P19 P19_c01.jpg scan_box=1051,1548,1253,1641 size=700x322 on=G07
2026-12-02 12:29:48 UTC  CROP  P19 P19_c02.jpg scan_box=770,1710,933,1800 size=700x387 on=G07
2026-12-02 12:29:48 UTC  CROP  P20 P20_c01.jpg scan_box=574,1792,898,1959 size=700x361
2026-12-02 12:29:49 UTC  CROP  P20 P20_c02.jpg scan_box=912,1903,1255,2063 size=700x327
2026-12-02 12:29:49 UTC  CROP  P20 P20_c03.jpg scan_box=911,1778,1459,1901 size=700x157
2026-12-02 12:31:24 UTC  READINGS  places=16 letters=32 seen_sha256=7bb49aa06de7c8bccad8e0ae8d90fdf8ee4ab79003fb29bc6231b8be5d5dcb26
2026-12-02 12:34:04 UTC  CROP  X01 X01_c01.jpg scan_box=1558,837,1676,1041 size=405x700 on=G03
2026-12-02 12:35:26 UTC  APPLY  places=16 changed=10 page_sha256=5160613de60caa603c7471a01b515f46b88b96abc769495cea9a7a61eb13fb53 answers_sha256=8ae64f80344ba99eccda6470843ca7cf99ac9b82ca4ab1fdca0135137a0ad241 unknown_commands=0
2026-12-02 12:35:26 UTC  DONE  all conditions hold
2026-12-02 12:57:54 UTC  DONE  all conditions hold
```
