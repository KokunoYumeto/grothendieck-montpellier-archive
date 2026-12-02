# How the run worked: Q56_01_56_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_01_56_017

Page: cote 56, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 10:19:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:36:54 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=20
2026-12-02 09:38:20 UTC  CROP  P01 P01_c01.jpg scan_box=1067,126,1158,190 size=700x492
2026-12-02 09:38:20 UTC  CROP  P02 P02_c01.jpg scan_box=1331,116,1534,200 size=700x290
2026-12-02 09:38:20 UTC  CROP  P04 P04_c01.jpg scan_box=1318,255,1500,333 size=700x300
2026-12-02 09:38:21 UTC  CROP  P05 P05_c01.jpg scan_box=992,320,1302,429 size=700x246
2026-12-02 09:38:21 UTC  CROP  P07 P07_c01.jpg scan_box=708,444,898,519 size=700x276
2026-12-02 09:38:21 UTC  CROP  P11 P11_c01.jpg scan_box=289,791,424,871 size=700x415
2026-12-02 09:38:21 UTC  CROP  P12 P12_c01.jpg scan_box=474,827,984,930 size=700x141
2026-12-02 09:38:21 UTC  CROP  P13 P13_c01.jpg scan_box=497,931,751,1181 size=700x689
2026-12-02 09:38:21 UTC  CROP  P13 P13_c02.jpg scan_box=994,923,1473,1010 size=700x127
2026-12-02 09:38:22 UTC  CROP  P14 P14_c01.jpg scan_box=513,1251,728,1352 size=700x329
2026-12-02 09:38:22 UTC  CROP  P15 P15_c01.jpg scan_box=777,1206,1242,1276 size=700x105
2026-12-02 09:38:22 UTC  CROP  P15 P15_c02.jpg scan_box=1249,1201,1487,1276 size=700x221
2026-12-02 09:38:23 UTC  CROP  P16 P16_c01.jpg scan_box=722,1292,1247,1351 size=700x79
2026-12-02 09:38:23 UTC  CROP  P17 P17_c01.jpg scan_box=590,1345,989,1453 size=700x189
2026-12-02 09:38:23 UTC  CROP  P17 P17_c02.jpg scan_box=1017,1344,1317,1444 size=700x233
2026-12-02 09:38:23 UTC  CROP  P18 P18_c01.jpg scan_box=682,1451,1559,1542 size=700x73
2026-12-02 09:38:23 UTC  CROP  P20 P20_c01.jpg scan_box=601,1616,1078,1697 size=700x119
2026-12-02 09:39:29 UTC  CROP  P15 P15_c03.jpg scan_box=1102,1212,1226,1266 size=700x305
2026-12-02 09:40:12 UTC  READINGS  places=15 letters=28 seen_sha256=a0ccaae1826f7d5f1180ac12088e0286623fa74284b6e1c30da2dbdc077ef78b
2026-12-02 09:45:18 UTC  APPLY  places=15 changed=12 page_sha256=e93de69010ff4888bff8244e4f224f12bc0ba6798309a12c9b6831f378c45ad7 answers_sha256=9e334d50166f340b82975a3b053689a3e200b2001304302bf9e1af373d6e3ac3 unknown_commands=0
2026-12-02 09:45:18 UTC  DONE  all conditions hold
2026-12-02 10:19:07 UTC  DONE  all conditions hold
```
