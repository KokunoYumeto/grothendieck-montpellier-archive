# How the run worked: Q132_03_132_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_03_132_016

Page: cote 132, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:55:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:40 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=41
2026-12-02 09:09:03 UTC  CROP  P04 P04_c01.jpg scan_box=226,123,502,197 size=700x188
2026-12-02 09:09:03 UTC  CROP  P06 P06_c01.jpg scan_box=1058,135,1156,187 size=700x371
2026-12-02 09:09:04 UTC  CROP  P07 P07_c01.jpg scan_box=402,198,552,258 size=700x280
2026-12-02 09:09:04 UTC  CROP  P10 P10_c01.jpg scan_box=336,241,636,344 size=700x240
2026-12-02 09:09:04 UTC  CROP  P14 P14_c01.jpg scan_box=950,348,1144,421 size=700x263
2026-12-02 09:09:04 UTC  CROP  P20 P20_c01.jpg scan_box=262,682,647,781 size=700x180
2026-12-02 09:09:04 UTC  CROP  P21 P21_c01.jpg scan_box=846,758,959,821 size=700x390
2026-12-02 09:09:05 UTC  CROP  P25 P25_c01.jpg scan_box=1351,941,1639,1023 size=700x199
2026-12-02 09:09:05 UTC  CROP  P26 P26_c01.jpg scan_box=594,1070,940,1154 size=700x170
2026-12-02 09:09:28 UTC  CROP  P26 P26_c02.jpg scan_box=852,1049,1411,1152 size=700x129
2026-12-02 09:09:28 UTC  CROP  P28 P28_c01.jpg scan_box=1462,1191,1589,1254 size=700x347
2026-12-02 09:09:28 UTC  CROP  P30 P30_c01.jpg scan_box=783,1438,897,1514 size=700x467
2026-12-02 09:09:28 UTC  CROP  P34 P34_c01.jpg scan_box=1490,1513,1621,1582 size=700x369
2026-12-02 09:09:28 UTC  CROP  P37 P37_c01.jpg scan_box=310,1840,394,1929 size=661x700
2026-12-02 09:09:29 UTC  CROP  P39 P39_c01.jpg scan_box=730,1837,834,1890 size=700x357
2026-12-02 09:09:29 UTC  CROP  P40 P40_c01.jpg scan_box=663,1894,1199,1966 size=700x94
2026-12-02 09:09:29 UTC  CROP  P41 P41_c01.jpg scan_box=303,1931,1016,2094 size=700x160
2026-12-02 09:09:29 UTC  CROP  X01 X01_c01.jpg scan_box=656,40,741,115 size=700x618 on=G01
2026-12-02 09:10:20 UTC  READINGS  places=18 letters=36 seen_sha256=0ec11d77b181d3857d33d1540bf642d930f53a3b091e6301657170ea1f48efe4
2026-12-02 09:11:24 UTC  CROP  P26 P26_c03.jpg scan_box=1091,1066,1198,1150 size=700x550
2026-12-02 09:11:24 UTC  CROP  P40 P40_c02.jpg scan_box=1343,1813,1539,1891 size=700x279
2026-12-02 09:13:37 UTC  APPLY  places=18 changed=6 page_sha256=aec6309e39cd8f24360270eeb3a73f11eeb098c37b34f59f02598367cdda80bc answers_sha256=38d6168ec05ac86148dfd87028debc66e9719fa8558b922a1d631571157a0f74 unknown_commands=0
2026-12-02 09:13:38 UTC  DONE  all conditions hold
2026-12-02 09:53:47 UTC  DONE  all conditions hold
2026-12-02 09:55:45 UTC  DONE  all conditions hold
```
