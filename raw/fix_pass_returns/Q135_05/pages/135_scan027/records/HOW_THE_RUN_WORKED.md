# How the run worked: Q135_05_135_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_05_135_027

Page: cote 135, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 18 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:54 UTC  PLACES  places=28 pictures=8 his=0 placed_by_map=33
2026-12-02 11:32:32 UTC  CROP  P01 P01_c01.jpg scan_box=353,55,519,110 size=700x232
2026-12-02 11:32:32 UTC  CROP  P03 P03_c01.jpg scan_box=685,179,759,232 size=700x501
2026-12-02 11:32:33 UTC  CROP  P04 P04_c01.jpg scan_box=1021,175,1203,231 size=700x215
2026-12-02 11:32:33 UTC  CROP  P05 P05_c01.jpg scan_box=216,315,407,379 size=700x235
2026-12-02 11:32:33 UTC  CROP  P06 P06_c01.jpg scan_box=840,328,931,381 size=700x408
2026-12-02 11:32:33 UTC  CROP  P08 P08_c01.jpg scan_box=841,463,931,513 size=700x389
2026-12-02 11:32:33 UTC  CROP  P09 P09_c01.jpg scan_box=1219,459,1313,516 size=700x424
2026-12-02 11:32:33 UTC  CROP  P11 P11_c01.jpg scan_box=513,572,683,636 size=700x264
2026-12-02 11:32:34 UTC  CROP  P12 P12_c01.jpg scan_box=1039,652,1112,707 size=700x527
2026-12-02 11:32:34 UTC  CROP  P13 P13_c01.jpg scan_box=918,734,1062,805 size=700x345
2026-12-02 11:32:34 UTC  CROP  P14 P14_c01.jpg scan_box=518,991,596,1050 size=700x529
2026-12-02 11:32:34 UTC  CROP  P15 P15_c01.jpg scan_box=800,998,882,1052 size=700x461
2026-12-02 11:32:34 UTC  CROP  P16 P16_c01.jpg scan_box=230,1221,580,1301 size=700x160
2026-12-02 11:32:35 UTC  CROP  P16 P16_c02.jpg scan_box=990,1195,1627,1268 size=700x80
2026-12-02 11:32:35 UTC  CROP  P18 P18_c01.jpg scan_box=341,1281,479,1332 size=700x259
2026-12-02 11:32:35 UTC  CROP  P20 P20_c01.jpg scan_box=984,1312,1128,1407 size=700x462
2026-12-02 11:32:35 UTC  CROP  P21 P21_c01.jpg scan_box=393,1535,752,1598 size=700x123 on=G06
2026-12-02 11:32:35 UTC  CROP  P22 P22_c01.jpg scan_box=769,1477,1420,1549 size=700x77
2026-12-02 11:32:36 UTC  CROP  P24 P24_c01.jpg scan_box=667,1575,802,1659 size=700x436
2026-12-02 11:32:36 UTC  CROP  P28 P28_c01.jpg scan_box=1129,1857,1485,1963 size=700x208
2026-12-02 11:32:36 UTC  CROP  P29 P29_c01.jpg scan_box=870,1962,985,2032 size=700x426
2026-12-02 11:32:36 UTC  CROP  P30 P30_c01.jpg scan_box=323,2129,546,2188 size=700x185
2026-12-02 11:32:36 UTC  CROP  P31 P31_c01.jpg scan_box=675,2089,887,2175 size=700x284
2026-12-02 11:32:37 UTC  CROP  P33 P33_c01.jpg scan_box=307,2251,722,2319 size=700x115
2026-12-02 11:33:38 UTC  CROP  P16 P16_c03.jpg scan_box=529,1210,1026,1273 size=700x89
2026-12-02 11:33:39 UTC  CROP  P19 P19_c01.jpg scan_box=783,1261,904,1320 size=700x341
2026-12-02 11:34:26 UTC  READINGS  places=28 letters=55 seen_sha256=fc90ea13daf7ce40382742ea92f0b926a16dd8363cc1ee767f44dd0f6c78a5a4
2026-12-02 11:36:12 UTC  CROP  P14 P14_c02.jpg scan_box=515,994,693,1053 size=700x232
2026-12-02 11:36:12 UTC  CROP  P21 P21_c02.jpg scan_box=411,1962,628,2030 size=700x219 on=G07
2026-12-02 11:36:12 UTC  CROP  P08 P08_c02.jpg scan_box=772,449,945,512 size=700x255
2026-12-02 11:36:13 UTC  CROP  P01 P01_c02.jpg scan_box=340,54,520,111 size=700x222
2026-12-02 11:38:27 UTC  APPLY  places=28 changed=6 page_sha256=fa6d7fad0ee3010da99d386cedd94e41056be0769f227646f34f9e746881f9ce answers_sha256=e7cfd86af383d82ed3f9dc0976d3c141c1d3bf1883164cc1e2794c1154667236 unknown_commands=0
2026-12-02 11:38:27 UTC  DONE  all conditions hold
2026-12-02 12:04:03 UTC  DONE  all conditions hold
```
