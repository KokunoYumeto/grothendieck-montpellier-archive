# How the run worked: P83_01_83_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_01_83_006

Page: cote 83, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:00:57 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=16
2026-12-02 08:01:33 UTC  CROP  P01 P01_c01.jpg scan_box=785,42,978,204 size=700x588
2026-12-02 08:01:33 UTC  CROP  P01 P01_c02.jpg scan_box=782,222,1012,325 size=700x313
2026-12-02 08:01:33 UTC  CROP  P01 P01_c03.jpg scan_box=1021,56,1393,202 size=700x275
2026-12-02 08:01:34 UTC  CROP  P02 P02_c01.jpg scan_box=642,396,802,455 size=700x258
2026-12-02 08:01:34 UTC  CROP  P03 P03_c01.jpg scan_box=819,374,1382,450 size=700x94
2026-12-02 08:01:34 UTC  CROP  P04 P04_c01.jpg scan_box=134,476,453,548 size=700x158
2026-12-02 08:01:34 UTC  CROP  P04 P04_c02.jpg scan_box=120,703,543,849 size=700x242 on=G03
2026-12-02 08:01:34 UTC  CROP  P05 P05_c01.jpg scan_box=726,530,875,680 size=695x700 on=G02
2026-12-02 08:01:34 UTC  CROP  P06 P06_c01.jpg scan_box=1024,556,1239,636 size=700x260 on=G02
2026-12-02 08:01:34 UTC  CROP  P07 P07_c01.jpg scan_box=729,713,972,786 size=700x210
2026-12-02 08:01:35 UTC  CROP  P08 P08_c01.jpg scan_box=866,781,1191,882 size=700x218
2026-12-02 08:01:35 UTC  CROP  P08 P08_c02.jpg scan_box=1220,766,1617,848 size=700x145
2026-12-02 08:01:35 UTC  CROP  P08 P08_c03.jpg scan_box=1269,914,1607,1087 size=700x358
2026-12-02 08:01:35 UTC  CROP  P09 P09_c01.jpg scan_box=1072,1126,1593,1265 size=700x187
2026-12-02 08:01:35 UTC  CROP  P10 P10_c01.jpg scan_box=727,1376,1066,1512 size=700x281
2026-12-02 08:01:35 UTC  CROP  P10 P10_c02.jpg scan_box=1135,1359,1534,1464 size=700x184
2026-12-02 08:01:35 UTC  CROP  P11 P11_c01.jpg scan_box=594,1498,946,1711 size=700x424
2026-12-02 08:01:36 UTC  CROP  P11 P11_c02.jpg scan_box=1104,1501,1559,1733 size=700x357
2026-12-02 08:01:36 UTC  CROP  P12 P12_c01.jpg scan_box=680,1719,1264,1848 size=700x155
2026-12-02 08:01:36 UTC  CROP  P13 P13_c01.jpg scan_box=932,1842,1227,1926 size=700x199
2026-12-02 08:01:36 UTC  CROP  P14 P14_c01.jpg scan_box=819,2137,1296,2231 size=700x138
2026-12-02 08:01:36 UTC  CROP  P15 P15_c01.jpg scan_box=1277,2079,1621,2224 size=700x295
2026-12-02 08:01:36 UTC  CROP  P16 P16_c01.jpg scan_box=415,2161,613,2236 size=700x265
2026-12-02 08:02:52 UTC  READINGS  places=16 letters=32 seen_sha256=215778c889c19b4e55a38ab7d1135c43786677d908a60483844ac3532d28e76c
2026-12-02 08:05:42 UTC  APPLY  places=16 changed=5 page_sha256=8a3f389ac9784b1ef0c02153ba6440e071d700bd9a754a7b1570bea815c8ceea answers_sha256=b4ad1141b9f6fd9ba0157a5aee88a8998815f26674d26be50cdb02443fbbd5db unknown_commands=0
2026-12-02 08:05:43 UTC  DONE  all conditions hold
2026-12-02 08:36:41 UTC  APPLY  places=16 changed=5 page_sha256=8a3f389ac9784b1ef0c02153ba6440e071d700bd9a754a7b1570bea815c8ceea answers_sha256=8c14976ea38ce69320b29613999da4fa0abee95ab2c30378e8fc82c0e51c4eac unknown_commands=0
2026-12-02 08:36:41 UTC  DONE  all conditions hold
2026-12-02 08:37:47 UTC  DONE  all conditions hold
```
