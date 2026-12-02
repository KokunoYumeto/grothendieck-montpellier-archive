# How the run worked: Q147sm_11_148_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q147sm_11_148_071

Page: cote 148, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:21 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=19
2026-12-02 15:47:56 UTC  CROP  P05 P05_c01.jpg scan_box=1236,479,1338,533 size=700x371
2026-12-02 15:47:56 UTC  CROP  P07 P07_c01.jpg scan_box=434,546,512,605 size=700x529
2026-12-02 15:47:56 UTC  CROP  P10 P10_c01.jpg scan_box=642,765,1104,906 size=700x214
2026-12-02 15:47:57 UTC  CROP  P12 P12_c01.jpg scan_box=581,955,816,1024 size=700x206
2026-12-02 15:47:57 UTC  CROP  P14 P14_c01.jpg scan_box=1108,1058,1191,1105 size=700x396 on=G03
2026-12-02 15:47:57 UTC  CROP  P16 P16_c01.jpg scan_box=1209,1138,1384,1233 size=700x380
2026-12-02 15:47:57 UTC  CROP  P17 P17_c01.jpg scan_box=1424,1323,1623,1390 size=700x236
2026-12-02 15:47:57 UTC  CROP  P18 P18_c01.jpg scan_box=974,1413,1219,1536 size=700x351
2026-12-02 15:47:57 UTC  CROP  P19 P19_c01.jpg scan_box=334,1526,594,1637 size=700x299
2026-12-02 15:47:58 UTC  CROP  P20 P20_c01.jpg scan_box=590,1722,1058,1848 size=700x188
2026-12-02 15:47:58 UTC  CROP  P21 P21_c01.jpg scan_box=296,1990,376,2052 size=700x542
2026-12-02 15:47:58 UTC  CROP  P22 P22_c01.jpg scan_box=960,1937,1153,2090 size=700x555
2026-12-02 15:47:58 UTC  CROP  X01 X01_c01.jpg scan_box=1413,1820,1580,1925 size=700x440 on=G05
2026-12-02 15:47:58 UTC  CROP  X02 X02_c01.jpg scan_box=495,442,595,510 size=700x476 on=G02
2026-12-02 15:48:54 UTC  READINGS  places=12 letters=14 seen_sha256=a3e5acc8c68dece27591dea8a9dc2dbb887a4395d564f6928a5fb8297db15042
2026-12-02 15:50:45 UTC  CROP  X01 X01_c02.jpg scan_box=742,144,898,246 size=700x458 on=G01
2026-12-02 15:50:45 UTC  CROP  X03 X03_c01.jpg scan_box=779,445,874,513 size=700x501 on=G02
2026-12-02 15:50:45 UTC  CROP  X04 X04_c01.jpg scan_box=524,519,716,642 size=700x448 on=G02
2026-12-02 15:50:45 UTC  CROP  X05 X05_c01.jpg scan_box=1207,956,1373,1045 size=700x375 on=G03
2026-12-02 15:50:46 UTC  CROP  X06 X06_c01.jpg scan_box=721,1963,891,2047 size=700x346 on=G06
2026-12-02 15:52:55 UTC  APPLY  places=12 changed=14 page_sha256=b685edbda42c4ca6b51332ce50f6c3c673d3099776afd658bd98d7bd81a5478d answers_sha256=75514251c1da223128c320bde382167263c2beb578eb5c5d3a99d3dae1e4fa69 unknown_commands=0
2026-12-02 15:52:55 UTC  DONE  all conditions hold
```
