# How the run worked: Q40_04_40_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_04_40_021

Page: cote 40, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:20 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=20
2026-12-02 11:54:37 UTC  CROP  P03 P03_c01.jpg scan_box=735,58,934,145 size=700x306
2026-12-02 11:54:37 UTC  CROP  P05 P05_c01.jpg scan_box=1404,217,1638,329 size=700x335
2026-12-02 11:54:37 UTC  CROP  P06 P06_c01.jpg scan_box=887,336,1432,425 size=700x114
2026-12-02 11:54:38 UTC  CROP  P07 P07_c01.jpg scan_box=245,579,819,685 size=700x129
2026-12-02 11:54:38 UTC  CROP  P08 P08_c01.jpg scan_box=545,665,662,777 size=700x670
2026-12-02 11:54:38 UTC  CROP  P09 P09_c01.jpg scan_box=881,671,1183,764 size=700x216
2026-12-02 11:54:39 UTC  CROP  P11 P11_c01.jpg scan_box=851,762,1013,881 size=700x514 on=G03
2026-12-02 11:54:39 UTC  CROP  P12 P12_c01.jpg scan_box=291,1382,639,1531 size=700x300
2026-12-02 11:54:40 UTC  CROP  P12 P12_c02.jpg scan_box=1512,1307,1716,1426 size=700x408
2026-12-02 11:54:40 UTC  CROP  P13 P13_c01.jpg scan_box=615,1737,1066,1840 size=700x160 on=G04
2026-12-02 11:54:41 UTC  CROP  P14 P14_c01.jpg scan_box=1235,1718,1615,1820 size=700x188 on=G04
2026-12-02 11:54:41 UTC  CROP  P15 P15_c01.jpg scan_box=636,1873,1040,1964 size=700x158
2026-12-02 11:55:40 UTC  CROP  P12 P12_c03.jpg scan_box=1196,1336,1446,1444 size=700x302
2026-12-02 11:55:40 UTC  CROP  P16 P16_c01.jpg scan_box=1066,1854,1342,1959 size=700x266
2026-12-02 11:55:41 UTC  CROP  P20 P20_c01.jpg scan_box=482,2050,1046,2172 size=700x151
2026-12-02 11:55:41 UTC  CROP  P21 P21_c01.jpg scan_box=7,1087,283,1649 size=344x700 on=page.jpg
2026-12-02 11:55:41 UTC  CROP  P21 P21_c02.jpg scan_box=7,592,283,1135 size=356x700 on=page.jpg
2026-12-02 11:57:50 UTC  CROP  P21 P21_c03.jpg scan_box=98,777,188,907 size=485x700 on=page.jpg
2026-12-02 11:58:33 UTC  READINGS  places=16 letters=32 seen_sha256=adf69cb6df24c373651fc6b8e292860a660585a13f3ab7909a46dd81609b2457
2026-12-02 12:05:21 UTC  APPLY  places=16 changed=6 page_sha256=a4fcdd9967877a189d8c2b548b761883aaf42ccfc32d5fef815407c2febcc6e0 answers_sha256=3c247aeaed8f25eff5722c84e49c6717fae264bc29d4e17b3e0fc9b1c6c15c70 unknown_commands=0
2026-12-02 12:05:21 UTC  DONE  all conditions hold
2026-12-02 12:06:51 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
