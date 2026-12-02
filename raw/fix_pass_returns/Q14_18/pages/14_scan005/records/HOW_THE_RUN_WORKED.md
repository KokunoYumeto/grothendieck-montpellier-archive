# How the run worked: Q14_18_14_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_18_14_005

Page: cote 14, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:39 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=22
2026-12-02 11:47:21 UTC  CROP  P01 P01_c01.jpg scan_box=1019,234,1118,281 size=700x332
2026-12-02 11:47:21 UTC  CROP  P03 P03_c01.jpg scan_box=1008,623,1194,745 size=700x459
2026-12-02 11:47:22 UTC  CROP  P04 P04_c01.jpg scan_box=1181,664,1334,745 size=700x371
2026-12-02 11:47:22 UTC  CROP  P06 P06_c01.jpg scan_box=1500,776,1716,848 size=700x233
2026-12-02 11:47:22 UTC  CROP  P07 P07_c01.jpg scan_box=719,836,1013,932 size=700x229 on=G03
2026-12-02 11:47:22 UTC  CROP  P08 P08_c01.jpg scan_box=1091,871,1179,938 size=700x533 on=G03
2026-12-02 11:47:22 UTC  CROP  P09 P09_c01.jpg scan_box=1431,868,1644,938 size=700x230 on=G03
2026-12-02 11:47:22 UTC  CROP  P10 P10_c01.jpg scan_box=1187,923,1358,1010 size=700x356
2026-12-02 11:47:22 UTC  CROP  P11 P11_c01.jpg scan_box=1041,1040,1537,1134 size=700x133
2026-12-02 11:47:23 UTC  CROP  P12 P12_c01.jpg scan_box=333,1151,548,1254 size=700x335
2026-12-02 11:47:23 UTC  CROP  P13 P13_c01.jpg scan_box=1518,1237,1663,1322 size=700x410
2026-12-02 11:47:23 UTC  CROP  P14 P14_c01.jpg scan_box=887,1350,1175,1461 size=700x270
2026-12-02 11:48:13 UTC  CROP  P06 P06_c02.jpg scan_box=341,873,579,965 size=700x271
2026-12-02 11:48:13 UTC  CROP  P16 P16_c01.jpg scan_box=851,1535,1430,1668 size=700x161
2026-12-02 11:48:13 UTC  CROP  P16 P16_c02.jpg scan_box=909,1690,1315,1773 size=700x143
2026-12-02 11:48:13 UTC  CROP  P16 P16_c03.jpg scan_box=336,1789,928,1896 size=700x127
2026-12-02 11:48:13 UTC  CROP  P18 P18_c01.jpg scan_box=722,2007,866,2098 size=700x442
2026-12-02 11:48:14 UTC  CROP  P19 P19_c01.jpg scan_box=1163,1979,1487,2051 size=700x156
2026-12-02 11:48:14 UTC  CROP  P20 P20_c01.jpg scan_box=864,2040,1276,2125 size=700x144
2026-12-02 11:48:14 UTC  CROP  P21 P21_c01.jpg scan_box=671,2072,1090,2176 size=700x174
2026-12-02 11:48:14 UTC  CROP  P23 P23_c01.jpg scan_box=3,2114,133,2208 size=700x506
2026-12-02 11:48:46 UTC  READINGS  places=18 letters=36 seen_sha256=4d02ab465fa160215848d577e1d42cfd53c7a09e9f83288008f9085cce042a5d
2026-12-02 11:49:15 UTC  CROP  P13 P13_c02.jpg scan_box=1257,1240,1414,1328 size=700x392
2026-12-02 11:49:15 UTC  CROP  P11 P11_c02.jpg scan_box=1236,1041,1321,1122 size=700x667
2026-12-02 11:51:24 UTC  APPLY  places=18 changed=6 page_sha256=1d38eb193c8d20f0a1a8e7623eaf1a5b86340fdd03888afe76f9142f2a7c04b8 answers_sha256=dd44c3d49884ca2e30f54c61e3dfdc9fdcb09f09e822c3903e84f49110c7b76e unknown_commands=0
2026-12-02 11:51:24 UTC  DONE  all conditions hold
2026-12-02 12:16:50 UTC  DONE  all conditions hold
```
