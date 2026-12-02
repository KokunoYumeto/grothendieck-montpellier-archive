# How the run worked: Q52_01_52_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_01_52_007

Page: cote 52, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:09 UTC.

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
| a letter | 5 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:30 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=25
2026-12-02 11:58:46 UTC  CROP  P01 P01_c01.jpg scan_box=358,113,473,182 size=700x420
2026-12-02 11:58:46 UTC  CROP  P02 P02_c01.jpg scan_box=914,119,1096,190 size=700x273
2026-12-02 11:58:46 UTC  CROP  P03 P03_c01.jpg scan_box=1188,132,1316,191 size=700x323
2026-12-02 11:58:46 UTC  CROP  P05 P05_c01.jpg scan_box=905,318,999,391 size=700x544
2026-12-02 11:58:46 UTC  CROP  P07 P07_c01.jpg scan_box=533,412,684,480 size=700x315
2026-12-02 11:58:47 UTC  CROP  P08 P08_c01.jpg scan_box=742,393,1011,478 size=700x221
2026-12-02 11:58:47 UTC  CROP  P09 P09_c01.jpg scan_box=758,493,873,561 size=700x414
2026-12-02 11:58:47 UTC  CROP  P12 P12_c01.jpg scan_box=515,939,1065,1080 size=700x179
2026-12-02 11:58:47 UTC  CROP  P13 P13_c01.jpg scan_box=1402,969,1614,1061 size=700x304
2026-12-02 11:58:47 UTC  CROP  P14 P14_c01.jpg scan_box=390,1110,623,1176 size=700x198
2026-12-02 11:58:48 UTC  CROP  P15 P15_c01.jpg scan_box=929,1102,1139,1172 size=700x233
2026-12-02 11:58:48 UTC  CROP  P16 P16_c01.jpg scan_box=435,1308,525,1394 size=700x669
2026-12-02 11:59:49 UTC  CROP  P17 P17_c01.jpg scan_box=844,1388,1050,1476 size=700x299
2026-12-02 11:59:49 UTC  CROP  P18 P18_c01.jpg scan_box=494,1454,671,1592 size=700x546
2026-12-02 11:59:50 UTC  CROP  P19 P19_c01.jpg scan_box=650,1511,935,1593 size=700x201
2026-12-02 11:59:50 UTC  CROP  P20 P20_c01.jpg scan_box=895,1466,1345,1539 size=700x114
2026-12-02 11:59:50 UTC  CROP  P20 P20_c02.jpg scan_box=1331,1448,1647,1519 size=700x157
2026-12-02 11:59:50 UTC  CROP  P21 P21_c01.jpg scan_box=456,1689,1111,1779 size=700x96
2026-12-02 11:59:50 UTC  CROP  P22 P22_c01.jpg scan_box=440,1847,563,1935 size=700x501
2026-12-02 11:59:51 UTC  CROP  P23 P23_c01.jpg scan_box=1230,1828,1530,1912 size=700x196
2026-12-02 11:59:51 UTC  CROP  P24 P24_c01.jpg scan_box=444,1900,1476,2013 size=700x77
2026-12-02 11:59:51 UTC  CROP  P25 P25_c01.jpg scan_box=830,2008,1076,2073 size=700x185
2026-12-02 12:00:53 UTC  CROP  P23 P23_c02.jpg scan_box=1358,1835,1492,1895 size=700x313
2026-12-02 12:00:53 UTC  CROP  P24 P24_c02.jpg scan_box=624,1906,1205,1967 size=700x73
2026-12-02 12:01:29 UTC  READINGS  places=21 letters=41 seen_sha256=9c8231cd0b6c6d7fbfd09c331097f8e48a85078712415b4cc0bce078f92f7679
2026-12-02 12:05:21 UTC  APPLY  places=21 changed=15 page_sha256=928c0a4659921739d132cc02170f1b081eaf199375cc2c8a22833d44dba74267 answers_sha256=a8c5f5dd5329ebaa25bc507a3d11be0dbd7bae805cbb7e989d83db335fd96afa unknown_commands=0
2026-12-02 12:05:21 UTC  DONE  all conditions hold
2026-12-02 12:10:45 UTC  DONE  all conditions hold
2026-12-02 12:11:47 UTC  DONE  all conditions hold
2026-12-02 12:14:09 UTC  DONE  all conditions hold
```
