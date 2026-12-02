# How the run worked: Q34_02_34_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_02_34_150

Page: cote 34, scan 150. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:07 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=24
2026-12-02 08:30:07 UTC  CROP  P01 P01_c01.jpg scan_box=257,125,340,194 size=700x582
2026-12-02 08:30:07 UTC  CROP  P04 P04_c01.jpg scan_box=1485,204,1648,265 size=700x262
2026-12-02 08:30:07 UTC  CROP  P05 P05_c01.jpg scan_box=471,267,613,329 size=700x306
2026-12-02 08:30:07 UTC  CROP  P06 P06_c01.jpg scan_box=629,265,684,330 size=592x700
2026-12-02 08:30:07 UTC  CROP  P08 P08_c01.jpg scan_box=641,345,833,433 size=700x321
2026-12-02 08:30:07 UTC  CROP  P10 P10_c01.jpg scan_box=585,492,837,581 size=700x247
2026-12-02 08:30:08 UTC  CROP  P11 P11_c01.jpg scan_box=642,571,786,639 size=700x331
2026-12-02 08:30:08 UTC  CROP  P12 P12_c01.jpg scan_box=1334,551,1530,612 size=700x218
2026-12-02 08:30:08 UTC  CROP  P13 P13_c01.jpg scan_box=707,668,1016,746 size=700x177
2026-12-02 08:30:08 UTC  CROP  P14 P14_c01.jpg scan_box=459,1035,1028,1158 size=700x151
2026-12-02 08:30:08 UTC  CROP  P15 P15_c01.jpg scan_box=534,1252,1145,1339 size=700x100
2026-12-02 08:30:08 UTC  CROP  P16 P16_c01.jpg scan_box=516,1332,717,1426 size=700x327
2026-12-02 08:30:08 UTC  CROP  P17 P17_c01.jpg scan_box=922,1314,1170,1391 size=700x217
2026-12-02 08:30:09 UTC  CROP  P18 P18_c01.jpg scan_box=285,1433,821,1503 size=700x91
2026-12-02 08:30:09 UTC  CROP  P19 P19_c01.jpg scan_box=1519,1267,1660,1355 size=700x437
2026-12-02 08:30:09 UTC  CROP  P20 P20_c01.jpg scan_box=620,1489,969,1566 size=700x154
2026-12-02 08:30:09 UTC  CROP  P21 P21_c01.jpg scan_box=485,1518,843,1603 size=700x166
2026-12-02 08:30:09 UTC  CROP  P22 P22_c01.jpg scan_box=730,1536,1553,1670 size=700x114
2026-12-02 08:30:09 UTC  CROP  P24 P24_c01.jpg scan_box=1098,1721,1642,1812 size=700x117
2026-12-02 08:31:19 UTC  CROP  P10 P10_c02.jpg scan_box=742,516,828,563 size=700x383
2026-12-02 08:31:19 UTC  CROP  P13 P13_c02.jpg scan_box=1530,656,1664,711 size=700x287
2026-12-02 08:31:19 UTC  CROP  P19 P19_c02.jpg scan_box=935,1414,1276,1507 size=700x191
2026-12-02 08:31:19 UTC  CROP  P20 P20_c02.jpg scan_box=1204,1479,1373,1569 size=700x373
2026-12-02 08:31:19 UTC  CROP  P21 P21_c02.jpg scan_box=1149,1497,1487,1573 size=700x157
2026-12-02 08:32:12 UTC  READINGS  places=20 letters=38 seen_sha256=f9ab6a19a0cd0beb6a5324688500d92b3f858a8efdd7ff92caabfd3b99a5cf24
2026-12-02 08:33:51 UTC  CROP  X01 X01_c01.jpg scan_box=290,645,390,697 size=700x364 on=G02
2026-12-02 08:33:51 UTC  CROP  P24 P24_c02.jpg scan_box=302,1733,823,1838 size=700x141
2026-12-02 08:33:51 UTC  CROP  P15 P15_c02.jpg scan_box=282,1158,1372,1255 size=700x62
2026-12-02 08:36:15 UTC  APPLY  places=20 changed=9 page_sha256=5c0a4af8fecd951af1d51167574b5976a08c44e8dc0f8f5fed9849442d040f30 answers_sha256=24931320c8961256ab0a8094c8617d3453434cab53573e59fb8a2b5ab33020ac unknown_commands=0
2026-12-02 08:36:15 UTC  DONE  all conditions hold
2026-12-02 09:01:38 UTC  DONE  all conditions hold
2026-12-02 09:02:43 UTC  DONE  all conditions hold
```
