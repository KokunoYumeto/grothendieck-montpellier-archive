# How the run worked: Q27_02_27_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_02_27_012

Page: cote 27, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:41 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=19
2026-12-02 09:02:02 UTC  CROP  P02 P02_c01.jpg scan_box=1111,52,1368,165 size=700x308
2026-12-02 09:02:02 UTC  CROP  P03 P03_c01.jpg scan_box=844,205,1191,292 size=700x176
2026-12-02 09:02:02 UTC  CROP  P04 P04_c01.jpg scan_box=986,298,1302,374 size=700x168
2026-12-02 09:02:02 UTC  CROP  P06 P06_c01.jpg scan_box=553,776,645,856 size=700x609
2026-12-02 09:02:02 UTC  CROP  P07 P07_c01.jpg scan_box=876,738,1016,852 size=700x570
2026-12-02 09:02:03 UTC  CROP  P09 P09_c01.jpg scan_box=656,873,761,952 size=700x527
2026-12-02 09:02:03 UTC  CROP  P10 P10_c01.jpg scan_box=1152,858,1252,949 size=700x637
2026-12-02 09:02:03 UTC  CROP  P11 P11_c01.jpg scan_box=859,947,1297,1043 size=700x153
2026-12-02 09:02:03 UTC  CROP  P12 P12_c01.jpg scan_box=1361,955,1468,1050 size=700x621
2026-12-02 09:02:03 UTC  CROP  P13 P13_c01.jpg scan_box=325,1091,677,1185 size=700x187
2026-12-02 09:02:03 UTC  CROP  P14 P14_c01.jpg scan_box=322,1181,604,1301 size=700x298
2026-12-02 09:02:04 UTC  CROP  P15 P15_c01.jpg scan_box=638,1188,1004,1285 size=700x186
2026-12-02 09:02:04 UTC  CROP  P16 P16_c01.jpg scan_box=1147,1150,1495,1288 size=700x278
2026-12-02 09:02:04 UTC  CROP  P18 P18_c01.jpg scan_box=737,1561,1187,1666 size=700x163
2026-12-02 09:03:19 UTC  READINGS  places=15 letters=29 seen_sha256=1f00589cc6291cc53cee8977b1eb37e777270db7945d7009b18d4f48d9f55ffa
2026-12-02 09:05:34 UTC  APPLY  places=15 changed=7 page_sha256=679e11a328679429f9ca6433ef44980629fb61639c645dbb8cb56780c642f131 answers_sha256=3ab43f0feae23df8c88049de2dea126aa0db1576c78088def03147076b0bbf46 unknown_commands=0
2026-12-02 09:05:35 UTC  DONE  all conditions hold
2026-12-02 09:24:33 UTC  DONE  all conditions hold
```
