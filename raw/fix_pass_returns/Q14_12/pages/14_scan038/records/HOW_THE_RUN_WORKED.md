# How the run worked: Q14_12_14_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_12_14_038

Page: cote 14, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:53 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=18
2026-12-02 12:45:20 UTC  CROP  P01 P01_c01.jpg scan_box=579,79,845,163 size=700x221
2026-12-02 12:45:20 UTC  CROP  P02 P02_c01.jpg scan_box=1012,87,1424,169 size=700x139
2026-12-02 12:45:21 UTC  CROP  P03 P03_c01.jpg scan_box=242,167,378,255 size=700x453
2026-12-02 12:45:21 UTC  CROP  P05 P05_c01.jpg scan_box=375,473,611,572 size=700x294
2026-12-02 12:45:21 UTC  CROP  P07 P07_c01.jpg scan_box=807,779,977,871 size=700x379
2026-12-02 12:45:21 UTC  CROP  P10 P10_c01.jpg scan_box=246,1181,360,1246 size=700x399
2026-12-02 12:45:21 UTC  CROP  P11 P11_c01.jpg scan_box=222,1248,655,1384 size=700x220
2026-12-02 12:45:22 UTC  CROP  P12 P12_c01.jpg scan_box=1238,1172,1639,1285 size=700x197
2026-12-02 12:45:22 UTC  CROP  P12 P12_c02.jpg scan_box=1000,1145,1217,1302 size=700x506
2026-12-02 12:45:22 UTC  CROP  P13 P13_c01.jpg scan_box=720,1530,1025,1626 size=700x220
2026-12-02 12:45:22 UTC  CROP  P14 P14_c01.jpg scan_box=216,1635,928,1780 size=700x143
2026-12-02 12:45:22 UTC  CROP  P17 P17_c01.jpg scan_box=620,1912,1016,2021 size=700x193
2026-12-02 12:45:23 UTC  CROP  P17 P17_c02.jpg scan_box=993,1927,1525,2013 size=700x113
2026-12-02 12:45:23 UTC  CROP  P18 P18_c01.jpg scan_box=592,2006,1038,2091 size=700x133
2026-12-02 12:45:23 UTC  CROP  P19 P19_c01.jpg scan_box=218,2083,634,2135 size=700x88
2026-12-02 12:45:23 UTC  CROP  P21 P21_c01.jpg scan_box=706,1324,981,1474 size=700x382 on=G03
2026-12-02 12:46:11 UTC  READINGS  places=14 letters=27 seen_sha256=8b3d50d8acff993ec7f05239e6a3e7d70c685c8dde2dd61218879bfcec52bf70
2026-12-02 12:47:19 UTC  CROP  P12 P12_c03.jpg scan_box=1404,1175,1560,1256 size=700x363
2026-12-02 12:47:19 UTC  CROP  X01 X01_c01.jpg scan_box=1401,2009,1665,2098 size=700x236 on=G04
2026-12-02 12:49:38 UTC  APPLY  places=14 changed=7 page_sha256=fa22ef355eb424cba473c2e6ce37dd4b4e098bf17bad9a9d660ad823dab00cd5 answers_sha256=e813e1f7b4b8f69f72358b6b606eb695a5f7fe46b2f0f2a6537a721ee6951916 unknown_commands=0
2026-12-02 12:49:38 UTC  DONE  all conditions hold
2026-12-02 13:05:52 UTC  DONE  all conditions hold
```
