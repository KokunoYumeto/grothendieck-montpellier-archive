# How the run worked: Q147sm_11_150_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q147sm_11_150_030

Page: cote 150, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P06 (none (G03 x0.73)).

## The log

```
2026-12-02 16:03:57 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=25
2026-12-02 16:04:40 UTC  CROP  P08 P08_c01.jpg scan_box=322,930,599,1060 size=700x329
2026-12-02 16:04:40 UTC  CROP  P12 P12_c01.jpg scan_box=338,1313,450,1426 size=694x700
2026-12-02 16:04:41 UTC  CROP  P13 P13_c01.jpg scan_box=689,1351,896,1452 size=700x342
2026-12-02 16:04:41 UTC  CROP  P14 P14_c01.jpg scan_box=1404,1328,1504,1414 size=700x602
2026-12-02 16:04:41 UTC  CROP  P15 P15_c01.jpg scan_box=1139,1425,1345,1516 size=700x309
2026-12-02 16:04:41 UTC  CROP  P17 P17_c01.jpg scan_box=321,1721,440,1838 size=700x688
2026-12-02 16:04:41 UTC  CROP  P24 P24_c01.jpg scan_box=340,2217,453,2277 size=700x372
2026-12-02 16:04:42 UTC  CROP  P25 P25_c01.jpg scan_box=757,2239,879,2318 size=700x453
2026-12-02 16:04:42 UTC  CROP  P27 P27_c01.jpg scan_box=15,352,539,856 size=700x673 on=page.jpg
2026-12-02 16:04:42 UTC  CROP  P28 P28_c01.jpg scan_box=15,852,539,1360 size=700x679 on=page.jpg
2026-12-02 16:22:31 UTC  CROP  X01 X01_c01.jpg scan_box=1405,1975,1536,2053 size=700x417 on=G06
2026-12-02 16:22:31 UTC  CROP  P28 P28_c02.jpg scan_box=295,1083,745,1195 size=700x174 on=G03
2026-12-02 16:23:14 UTC  READINGS  places=11 letters=14 seen_sha256=eb5583ef436f6ade94d88c1e98222ad58c0ab899f58bed2a1d4203cf453125b7
2026-12-02 16:23:38 UTC  CROP  X02 X02_c01.jpg scan_box=427,862,781,953 size=700x180 on=G03
2026-12-02 16:28:31 UTC  APPLY  places=11 changed=6 page_sha256=b70b19cbc0347750c41bcc1021940f138b5b5ce8643d2fe60b16974d83762490 answers_sha256=162ce3517b939dcc8ec08c35f0128d80d8967a27552dbee850e982ef9a82aed7 unknown_commands=0
2026-12-02 16:28:31 UTC  DONE  all conditions hold
2026-12-02 16:28:32 UTC  DONE  all conditions hold
```
