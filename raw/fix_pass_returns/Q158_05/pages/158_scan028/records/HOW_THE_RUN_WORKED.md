# How the run worked: Q158_05_158_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_05_158_028

Page: cote 158, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 18 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:08:02 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=22
2026-12-02 12:10:33 UTC  CROP  P01 P01_c01.jpg scan_box=610,66,738,130 size=700x350
2026-12-02 12:10:33 UTC  CROP  P01 P01_c02.jpg scan_box=1048,52,1201,131 size=700x361
2026-12-02 12:10:34 UTC  CROP  P02 P02_c01.jpg scan_box=787,162,956,248 size=700x356
2026-12-02 12:10:34 UTC  CROP  P02 P02_c02.jpg scan_box=1209,180,1494,263 size=700x204
2026-12-02 12:10:34 UTC  CROP  P03 P03_c01.jpg scan_box=572,403,962,504 size=700x181
2026-12-02 12:10:34 UTC  CROP  P05 P05_c01.jpg scan_box=752,781,857,880 size=700x660
2026-12-02 12:10:35 UTC  CROP  P06 P06_c01.jpg scan_box=1373,774,1568,879 size=700x377
2026-12-02 12:10:35 UTC  CROP  P07 P07_c01.jpg scan_box=1037,886,1317,1018 size=700x330
2026-12-02 12:10:35 UTC  CROP  P08 P08_c01.jpg scan_box=699,996,854,1089 size=700x420
2026-12-02 12:10:35 UTC  CROP  P09 P09_c01.jpg scan_box=1213,988,1516,1086 size=700x226
2026-12-02 12:10:35 UTC  CROP  P10 P10_c01.jpg scan_box=1082,1088,1312,1174 size=700x262
2026-12-02 12:10:36 UTC  CROP  P11 P11_c01.jpg scan_box=709,1323,1017,1445 size=700x277
2026-12-02 12:10:36 UTC  CROP  P11 P11_c02.jpg scan_box=1042,1308,1566,1511 size=700x271
2026-12-02 12:10:36 UTC  CROP  P12 P12_c01.jpg scan_box=912,1687,1212,1809 size=700x285
2026-12-02 12:10:36 UTC  CROP  P13 P13_c01.jpg scan_box=634,1843,807,1948 size=700x425
2026-12-02 12:10:37 UTC  CROP  P14 P14_c01.jpg scan_box=279,1965,422,2042 size=700x377
2026-12-02 12:10:37 UTC  CROP  P16 P16_c01.jpg scan_box=1273,1898,1450,1987 size=700x352
2026-12-02 12:10:37 UTC  CROP  P17 P17_c01.jpg scan_box=615,2036,812,2141 size=700x373
2026-12-02 12:10:37 UTC  CROP  P18 P18_c01.jpg scan_box=1100,2010,1218,2104 size=700x558
2026-12-02 12:10:38 UTC  CROP  P19 P19_c01.jpg scan_box=1427,1996,1631,2112 size=700x398
2026-12-02 12:10:38 UTC  CROP  P20 P20_c01.jpg scan_box=1301,2083,1529,2184 size=700x310
2026-12-02 12:10:39 UTC  CROP  P21 P21_c01.jpg scan_box=1526,2093,1682,2193 size=700x449
2026-12-02 12:10:39 UTC  CROP  P22 P22_c01.jpg scan_box=722,2201,1226,2328 size=700x176
2026-12-02 12:13:21 UTC  CROP  P11 P11_c03.jpg scan_box=600,1506,762,1603 size=700x419 on=G03
2026-12-02 12:14:01 UTC  READINGS  places=21 letters=42 seen_sha256=fc14f9bc095915f25684d3252524286d2ab2bbd5a5a95b09c7abb986c4a197de
2026-12-02 12:18:16 UTC  APPLY  places=21 changed=2 page_sha256=ac151130e35eb0e87022431f3dc8f42c3b3945719cf3cbc2782d7d153f44a38e answers_sha256=804847def6c3467d0558a365f6f5bd0f57c2ce9eee0eae07465d3337f44dfe60 unknown_commands=0
2026-12-02 12:18:16 UTC  DONE  all conditions hold
2026-12-02 12:20:16 UTC  DONE  all conditions hold
2026-12-02 12:23:14 UTC  DONE  all conditions hold
```
