# How the run worked: Q121_03_121_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_03_121_031

Page: cote 121, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: X02 (none (G05 x1.00)).

## The log

```
2026-12-02 12:51:16 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-02 12:51:56 UTC  CROP  P02 P02_c01.jpg scan_box=559,395,1001,516 size=700x192
2026-12-02 12:51:57 UTC  CROP  P05 P05_c01.jpg scan_box=667,687,935,800 size=700x295
2026-12-02 12:51:57 UTC  CROP  P06 P06_c01.jpg scan_box=929,693,1251,776 size=700x180
2026-12-02 12:51:57 UTC  CROP  P08 P08_c01.jpg scan_box=660,854,996,944 size=700x188
2026-12-02 12:51:57 UTC  CROP  P10 P10_c01.jpg scan_box=785,1065,1038,1135 size=700x194
2026-12-02 12:51:58 UTC  CROP  P12 P12_c01.jpg scan_box=1297,1412,1387,1478 size=700x513
2026-12-02 12:51:58 UTC  CROP  P13 P13_c01.jpg scan_box=1388,1407,1468,1474 size=700x586
2026-12-02 12:51:58 UTC  CROP  P14 P14_c01.jpg scan_box=355,1523,460,1587 size=700x427
2026-12-02 12:51:58 UTC  CROP  P15 P15_c01.jpg scan_box=250,1876,331,1953 size=700x665
2026-12-02 12:51:59 UTC  CROP  P17 P17_c01.jpg scan_box=1065,1843,1342,1913 size=700x177
2026-12-02 12:51:59 UTC  CROP  P18 P18_c01.jpg scan_box=1468,1840,1609,1904 size=700x318
2026-12-02 12:51:59 UTC  CROP  P19 P19_c01.jpg scan_box=559,1932,847,2002 size=700x170
2026-12-02 12:53:25 UTC  CROP  P20 P20_c01.jpg scan_box=212,731,276,811 size=560x700 on=G02
2026-12-02 12:53:25 UTC  CROP  P19 P19_c02.jpg scan_box=359,1945,556,2011 size=700x235
2026-12-02 12:53:26 UTC  CROP  X01 X01_c01.jpg scan_box=1063,1342,1143,1435 size=602x700 on=G04
2026-12-02 12:54:40 UTC  READINGS  places=13 letters=24 seen_sha256=d3c9f7f1ef9e58b83455d9ec08f8ff05a0feb1406d1e4543644d0e3c411f1845
2026-12-02 12:57:26 UTC  APPLY  places=13 changed=8 page_sha256=dba916cb9dbf7fc363623693563a54c2d5bbfd55cfd2a85c60726949c1be5ff6 answers_sha256=f87bedc6b91f0b37b80f58323a1d7506259def6b130e8b0c53d9a912a17056e3 unknown_commands=0
2026-12-02 12:57:27 UTC  DONE  all conditions hold
2026-12-02 13:25:51 UTC  DONE  all conditions hold
```
