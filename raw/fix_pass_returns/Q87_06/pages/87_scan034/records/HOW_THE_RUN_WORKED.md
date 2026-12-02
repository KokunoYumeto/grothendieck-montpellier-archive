# How the run worked: Q87_06_87_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_06_87_034

Page: cote 87, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:15 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=20
2026-12-02 09:21:11 UTC  CROP  P01 P01_c01.jpg scan_box=178,98,487,197 size=700x224
2026-12-02 09:21:11 UTC  CROP  P02 P02_c01.jpg scan_box=751,194,880,264 size=700x380
2026-12-02 09:21:12 UTC  CROP  P02 P02_c02.jpg scan_box=1517,118,1648,190 size=700x385
2026-12-02 09:21:12 UTC  CROP  P04 P04_c01.jpg scan_box=180,401,479,535 size=700x314
2026-12-02 09:21:12 UTC  CROP  P05 P05_c01.jpg scan_box=864,428,1019,507 size=700x357
2026-12-02 09:21:12 UTC  CROP  P06 P06_c01.jpg scan_box=766,512,891,600 size=700x493
2026-12-02 09:21:13 UTC  CROP  P07 P07_c01.jpg scan_box=995,505,1054,601 size=430x700
2026-12-02 09:21:13 UTC  CROP  P08 P08_c01.jpg scan_box=185,848,513,951 size=700x220
2026-12-02 09:21:13 UTC  CROP  P12 P12_c01.jpg scan_box=1294,934,1532,1011 size=700x226
2026-12-02 09:21:13 UTC  CROP  P13 P13_c01.jpg scan_box=541,1034,952,1116 size=700x140
2026-12-02 09:21:13 UTC  CROP  P14 P14_c01.jpg scan_box=622,1161,1136,1264 size=700x140
2026-12-02 09:21:14 UTC  CROP  P15 P15_c01.jpg scan_box=227,1219,546,1385 size=700x364
2026-12-02 09:21:14 UTC  CROP  P15 P15_c02.jpg scan_box=164,1343,560,1530 size=700x331
2026-12-02 09:21:14 UTC  CROP  P15 P15_c03.jpg scan_box=316,1381,432,1475 size=700x567
2026-12-02 09:21:14 UTC  CROP  P16 P16_c01.jpg scan_box=716,1385,1222,1505 size=700x166
2026-12-02 09:21:14 UTC  CROP  P16 P16_c02.jpg scan_box=788,1495,1042,1610 size=700x317
2026-12-02 09:21:15 UTC  CROP  P16 P16_c03.jpg scan_box=782,1567,1207,1764 size=700x324 on=G06
2026-12-02 09:21:15 UTC  CROP  P17 P17_c01.jpg scan_box=255,1601,512,1903 size=596x700
2026-12-02 09:21:15 UTC  CROP  P18 P18_c01.jpg scan_box=746,1825,836,1900 size=700x583
2026-12-02 09:21:15 UTC  CROP  P19 P19_c01.jpg scan_box=1265,1823,1536,1888 size=700x168
2026-12-02 09:21:15 UTC  CROP  P20 P20_c01.jpg scan_box=1037,1963,1175,2158 size=495x700
2026-12-02 09:22:50 UTC  READINGS  places=16 letters=31 seen_sha256=7e9019df82eb52ea93b189322cf0f4f01e07dc51f164bae504675dcd7f6dd914
2026-12-02 09:24:44 UTC  CROP  P04 P04_c02.jpg scan_box=433,445,507,500 size=700x520
2026-12-02 09:24:44 UTC  CROP  P14 P14_c02.jpg scan_box=1284,1170,1582,1235 size=700x153
2026-12-02 09:24:44 UTC  CROP  P20 P20_c02.jpg scan_box=1224,1897,1533,1965 size=700x154
2026-12-02 09:25:55 UTC  APPLY  places=16 changed=9 page_sha256=275a76414e33adeca28724ab4210f4ad47444d818efe8ca9de1468b025ba02cf answers_sha256=737acbccf932bd379a4aa353b0c153389b391828dcc19b6f7bc0a5e1c3e15841 unknown_commands=0
2026-12-02 09:25:55 UTC  DONE  all conditions hold
2026-12-02 09:48:36 UTC  DONE  all conditions hold
```
