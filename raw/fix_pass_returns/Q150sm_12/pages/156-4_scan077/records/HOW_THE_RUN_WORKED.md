# How the run worked: Q150sm_12_156-4_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150sm_12_156-4_077

Page: cote 156-4, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:21 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-02 15:50:22 UTC  CROP  P01 P01_c01.jpg scan_box=225,73,386,206 size=700x578
2026-12-02 15:50:22 UTC  CROP  P02 P02_c01.jpg scan_box=629,255,725,402 size=457x700
2026-12-02 15:50:23 UTC  CROP  P03 P03_c01.jpg scan_box=216,539,296,626 size=644x700
2026-12-02 15:50:23 UTC  CROP  P04 P04_c01.jpg scan_box=943,521,1019,602 size=657x700
2026-12-02 15:50:23 UTC  CROP  P06 P06_c01.jpg scan_box=635,626,697,690 size=678x700
2026-12-02 15:50:24 UTC  CROP  P07 P07_c01.jpg scan_box=930,619,1356,711 size=700x151
2026-12-02 15:50:24 UTC  CROP  P08 P08_c01.jpg scan_box=216,730,291,801 size=700x663
2026-12-02 15:50:25 UTC  CROP  P09 P09_c01.jpg scan_box=320,788,644,884 size=700x207
2026-12-02 15:50:25 UTC  CROP  P10 P10_c01.jpg scan_box=600,888,672,961 size=690x700
2026-12-02 15:50:26 UTC  CROP  P11 P11_c01.jpg scan_box=943,848,1198,939 size=700x250
2026-12-02 15:50:26 UTC  CROP  P12 P12_c01.jpg scan_box=148,978,634,1077 size=700x143 on=G03
2026-12-02 15:50:27 UTC  CROP  P13 P13_c01.jpg scan_box=198,1073,280,1144 size=700x606
2026-12-02 15:50:27 UTC  CROP  P14 P14_c01.jpg scan_box=347,1035,1010,1157 size=700x129
2026-12-02 15:50:28 UTC  CROP  P18 P18_c01.jpg scan_box=464,1420,569,1506 size=700x573
2026-12-02 15:50:28 UTC  CROP  P19 P19_c01.jpg scan_box=188,1506,468,1606 size=700x250
2026-12-02 15:50:29 UTC  CROP  P22 P22_c01.jpg scan_box=1078,1695,1642,1836 size=700x175
2026-12-02 15:50:29 UTC  CROP  P23 P23_c01.jpg scan_box=869,2122,1211,2287 size=700x338
2026-12-02 15:50:30 UTC  CROP  P23 P23_c02.jpg scan_box=1258,2109,1658,2277 size=700x294
2026-12-02 15:50:30 UTC  CROP  P25 P25_c01.jpg scan_box=1220,1547,1657,1738 size=700x306 on=G04
2026-12-02 15:58:38 UTC  CROP  P05 P05_c01.jpg scan_box=552,642,612,699 size=700x665
2026-12-02 15:58:39 UTC  CROP  P22 P22_c02.jpg scan_box=581,2042,790,2147 size=700x352
2026-12-02 15:59:30 UTC  READINGS  places=19 letters=31 seen_sha256=ddb5525cf46b1760fc812a5faa4787485736d5c39781f8d847e646e3b90d5fbd
2026-12-02 16:02:46 UTC  APPLY  places=19 changed=8 page_sha256=345ef6a859e527123203e0fe2b18cc1779cd81b86a1b430fadf44b070a11bbb1 answers_sha256=eb932f5a9d674adf19a8f23cf37b385b3cacb07ba59b9e02de9693d76877053e unknown_commands=0
2026-12-02 16:02:46 UTC  DONE  all conditions hold
```
