# How the run worked: Q89_04_89_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_04_89_020

Page: cote 89, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:18 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=23
2026-12-02 11:41:08 UTC  CROP  P02 P02_c01.jpg scan_box=605,48,713,119 size=700x460
2026-12-02 11:41:08 UTC  CROP  P03 P03_c01.jpg scan_box=963,61,1190,128 size=700x207
2026-12-02 11:41:09 UTC  CROP  P04 P04_c01.jpg scan_box=219,263,347,320 size=700x312
2026-12-02 11:41:09 UTC  CROP  P05 P05_c01.jpg scan_box=929,326,1173,378 size=700x149
2026-12-02 11:41:09 UTC  CROP  P06 P06_c01.jpg scan_box=380,331,718,428 size=700x201
2026-12-02 11:41:09 UTC  CROP  P07 P07_c01.jpg scan_box=965,359,1063,424 size=700x464
2026-12-02 11:41:09 UTC  CROP  P08 P08_c01.jpg scan_box=1060,398,1190,449 size=700x275
2026-12-02 11:41:10 UTC  CROP  P09 P09_c01.jpg scan_box=714,433,849,485 size=700x270
2026-12-02 11:41:10 UTC  CROP  P10 P10_c01.jpg scan_box=1068,537,1182,586 size=700x301
2026-12-02 11:41:10 UTC  CROP  P11 P11_c01.jpg scan_box=327,679,981,738 size=700x63
2026-12-02 11:41:10 UTC  CROP  P12 P12_c01.jpg scan_box=127,700,433,746 size=700x105
2026-12-02 11:41:10 UTC  CROP  P13 P13_c01.jpg scan_box=597,708,1177,773 size=700x78
2026-12-02 11:41:10 UTC  CROP  P16 P16_c01.jpg scan_box=262,869,579,945 size=700x168
2026-12-02 11:41:11 UTC  CROP  P17 P17_c01.jpg scan_box=964,947,1105,1016 size=700x343
2026-12-02 11:41:11 UTC  CROP  P18 P18_c01.jpg scan_box=802,1008,1063,1061 size=700x142
2026-12-02 11:41:11 UTC  CROP  P20 P20_c01.jpg scan_box=915,1331,1117,1400 size=700x239
2026-12-02 11:41:11 UTC  CROP  P23 P23_c01.jpg scan_box=1069,1480,1147,1545 size=700x583
2026-12-02 11:43:54 UTC  READINGS  places=18 letters=36 seen_sha256=2d609f9559cb68297451935b908377b44022d2440d155bd724585bd3734e9ee1
2026-12-02 11:46:09 UTC  CROP  P11 P11_c02.jpg scan_box=680,682,980,732 size=700x117
2026-12-02 11:46:10 UTC  CROP  P18 P18_c02.jpg scan_box=817,1017,858,1058 size=700x700
2026-12-02 11:47:13 UTC  CROP  P18 P18_c03.jpg scan_box=246,932,288,976 size=668x700
2026-12-02 11:49:07 UTC  APPLY  places=18 changed=9 page_sha256=2d29b8925e016ca463b60c66144b217061d7cc09de093078784c1b4304c69673 answers_sha256=26c7411b95a993e6a83ed7646db104de2228dbf4d0fcd26d9b21d004968683ec unknown_commands=0
2026-12-02 11:49:07 UTC  DONE  all conditions hold
2026-12-02 12:01:15 UTC  DONE  all conditions hold
```
