# How the run worked: Q91_07_91_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_07_91_048

Page: cote 91, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 09:58:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:12 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=36
2026-12-02 09:23:30 UTC  CROP  P02 P02_c01.jpg scan_box=374,224,744,303 size=700x149
2026-12-02 09:23:30 UTC  CROP  P03 P03_c01.jpg scan_box=986,225,1148,293 size=700x294
2026-12-02 09:23:30 UTC  CROP  P04 P04_c01.jpg scan_box=554,534,754,612 size=700x273
2026-12-02 09:23:30 UTC  CROP  P10 P10_c01.jpg scan_box=433,713,913,799 size=700x125
2026-12-02 09:23:30 UTC  CROP  P11 P11_c01.jpg scan_box=1401,772,1609,925 size=700x515
2026-12-02 09:23:30 UTC  CROP  P12 P12_c01.jpg scan_box=731,993,886,1058 size=700x294
2026-12-02 09:23:31 UTC  CROP  P15 P15_c01.jpg scan_box=1432,1052,1660,1164 size=700x344
2026-12-02 09:23:31 UTC  CROP  P16 P16_c01.jpg scan_box=350,1200,560,1271 size=700x237
2026-12-02 09:23:31 UTC  CROP  P17 P17_c01.jpg scan_box=1301,1195,1506,1270 size=700x256
2026-12-02 09:23:31 UTC  CROP  P18 P18_c01.jpg scan_box=476,1277,566,1384 size=589x700
2026-12-02 09:23:31 UTC  CROP  P19 P19_c01.jpg scan_box=987,1258,1501,1368 size=700x150
2026-12-02 09:23:32 UTC  CROP  P20 P20_c01.jpg scan_box=387,1444,488,1524 size=700x554
2026-12-02 09:23:32 UTC  CROP  P21 P21_c01.jpg scan_box=1130,1445,1397,1537 size=700x241
2026-12-02 09:23:32 UTC  CROP  P25 P25_c01.jpg scan_box=886,1661,1320,1769 size=700x174
2026-12-02 09:23:32 UTC  CROP  P27 P27_c01.jpg scan_box=392,1769,670,1854 size=700x214
2026-12-02 09:23:32 UTC  CROP  P31 P31_c01.jpg scan_box=629,1925,844,2016 size=700x296
2026-12-02 09:23:32 UTC  CROP  P31 P31_c02.jpg scan_box=836,1893,1077,2001 size=700x314
2026-12-02 09:23:32 UTC  CROP  P33 P33_c01.jpg scan_box=905,1979,1050,2068 size=700x430
2026-12-02 09:23:33 UTC  CROP  P35 P35_c01.jpg scan_box=429,2071,558,2137 size=700x358
2026-12-02 09:23:33 UTC  CROP  P37 P37_c01.jpg scan_box=61,1422,294,1621 size=700x598
2026-12-02 09:23:33 UTC  CROP  P38 P38_c01.jpg scan_box=45,2072,108,2111 size=700x433 on=G06
2026-12-02 09:24:48 UTC  READINGS  places=20 letters=37 seen_sha256=7da9f76b9f0f861c14ba9d13383bc3ec81c5d82add8fd171a51de67f47a057a9
2026-12-02 09:26:45 UTC  CROP  P27 P27_c02.jpg scan_box=1395,1683,1593,1761 size=700x276
2026-12-02 09:26:45 UTC  CROP  P37 P37_c02.jpg scan_box=83,1378,300,1608 size=660x700 on=G04
2026-12-02 09:26:45 UTC  CROP  X01 X01_c01.jpg scan_box=883,1613,1164,1708 size=700x237 on=G04
2026-12-02 09:28:57 UTC  APPLY  places=20 changed=13 page_sha256=846a73a43d6b09c05495ef22704bf5bb5162b73f595ba0b06a434661e9d53592 answers_sha256=90e71d667d5de61905f66ffc7ea4d673fb80315756ab03fee4a3600a15d7d9e7 unknown_commands=0
2026-12-02 09:28:57 UTC  DONE  all conditions hold
2026-12-02 09:58:01 UTC  DONE  all conditions hold
```
