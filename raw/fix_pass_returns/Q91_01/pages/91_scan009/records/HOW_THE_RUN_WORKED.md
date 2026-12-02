# How the run worked: Q91_01_91_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_01_91_009

Page: cote 91, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:36 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=22
2026-12-02 13:14:56 UTC  CROP  P01 P01_c01.jpg scan_box=895,144,1061,226 size=700x346
2026-12-02 13:14:57 UTC  CROP  P03 P03_c01.jpg scan_box=253,298,423,372 size=700x305
2026-12-02 13:14:57 UTC  CROP  P04 P04_c01.jpg scan_box=534,246,874,358 size=700x231
2026-12-02 13:14:57 UTC  CROP  P05 P05_c01.jpg scan_box=1132,270,1460,335 size=700x139
2026-12-02 13:14:57 UTC  CROP  P06 P06_c01.jpg scan_box=283,370,593,451 size=700x183
2026-12-02 13:14:57 UTC  CROP  P10 P10_c01.jpg scan_box=1414,486,1639,557 size=700x221
2026-12-02 13:14:58 UTC  CROP  P11 P11_c01.jpg scan_box=767,699,896,771 size=700x391
2026-12-02 13:14:58 UTC  CROP  P12 P12_c01.jpg scan_box=1000,686,1217,779 size=700x300
2026-12-02 13:14:58 UTC  CROP  P14 P14_c01.jpg scan_box=716,982,821,1084 size=700x680
2026-12-02 13:14:58 UTC  CROP  P15 P15_c01.jpg scan_box=902,948,1522,1071 size=700x139 on=G03
2026-12-02 13:14:59 UTC  CROP  P17 P17_c01.jpg scan_box=792,1062,954,1150 size=700x380
2026-12-02 13:14:59 UTC  CROP  P18 P18_c01.jpg scan_box=314,1183,821,1265 size=700x113
2026-12-02 13:14:59 UTC  CROP  P19 P19_c01.jpg scan_box=1389,1135,1596,1206 size=700x240
2026-12-02 13:14:59 UTC  CROP  P22 P22_c01.jpg scan_box=605,1920,855,2015 size=700x266
2026-12-02 13:14:59 UTC  CROP  P22 P22_c02.jpg scan_box=978,1900,1294,1991 size=700x202
2026-12-02 13:15:48 UTC  CROP  P22 P22_c03.jpg scan_box=349,2049,1018,2137 size=700x92
2026-12-02 13:17:50 UTC  READINGS  places=14 letters=27 seen_sha256=6e556fcad52ce33ea55a086c260f2d0081f1edbd554b5f76a28362404f025e5e
2026-12-02 13:21:49 UTC  CROP  X01 X01_c01.jpg scan_box=797,1355,955,1447 size=700x408 on=G03
2026-12-02 13:25:14 UTC  APPLY  places=14 changed=8 page_sha256=cd2fefe2b00c5b95155ad8cc52a5372a5ccfdc7bb5c36158b93429c3255f37e9 answers_sha256=5a4232c98a8d8cab34033c768bae78ccb4bf12b8b696bdb056a4339118666ec6 unknown_commands=0
2026-12-02 13:25:14 UTC  DONE  all conditions hold
2026-12-02 13:27:14 UTC  DONE  all conditions hold
```
