# How the run worked: Q63sm_06_66_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63sm_06_66_004

Page: cote 66, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 6 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:37 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=20
2026-12-02 15:48:28 UTC  CROP  P01 P01_c01.jpg scan_box=340,157,804,241 size=700x127
2026-12-02 15:48:29 UTC  CROP  P03 P03_c01.jpg scan_box=1223,131,1484,255 size=700x333
2026-12-02 15:48:29 UTC  CROP  P04 P04_c01.jpg scan_box=1086,308,1377,384 size=700x183 on=G02
2026-12-02 15:48:29 UTC  CROP  P06 P06_c01.jpg scan_box=678,461,936,539 size=700x212
2026-12-02 15:48:29 UTC  CROP  P07 P07_c01.jpg scan_box=825,502,1145,576 size=700x162
2026-12-02 15:48:29 UTC  CROP  P08 P08_c01.jpg scan_box=1328,493,1415,560 size=700x539
2026-12-02 15:48:29 UTC  CROP  P09 P09_c01.jpg scan_box=867,545,1175,609 size=700x145
2026-12-02 15:48:30 UTC  CROP  P10 P10_c01.jpg scan_box=1006,569,1585,664 size=700x115
2026-12-02 15:48:30 UTC  CROP  P11 P11_c01.jpg scan_box=1465,814,1680,876 size=700x202
2026-12-02 15:48:30 UTC  CROP  P14 P14_c01.jpg scan_box=462,1267,581,1343 size=700x447
2026-12-02 15:48:30 UTC  CROP  P15 P15_c01.jpg scan_box=1239,1568,1527,1649 size=700x197
2026-12-02 15:48:30 UTC  CROP  P16 P16_c01.jpg scan_box=294,1786,404,1866 size=700x509
2026-12-02 15:48:31 UTC  CROP  P17 P17_c01.jpg scan_box=297,1866,428,1948 size=700x438
2026-12-02 15:48:31 UTC  CROP  P19 P19_c01.jpg scan_box=648,2070,886,2131 size=700x179
2026-12-02 15:48:31 UTC  CROP  P20 P20_c01.jpg scan_box=1244,2094,1659,2160 size=700x111
2026-12-02 15:48:31 UTC  CROP  P22 P22_c01.jpg scan_box=19,2016,398,2195 size=700x331 on=page.jpg
2026-12-02 15:49:42 UTC  READINGS  places=16 letters=21 seen_sha256=b63bdf3c556e368c955c3570f3db505a47f935383ff3e5b983bbb7cee1be19a7
2026-12-02 15:51:22 UTC  CROP  P01 P01_c02.jpg scan_box=574,166,677,237 size=700x483
2026-12-02 15:51:23 UTC  CROP  P10 P10_c02.jpg scan_box=1259,559,1614,631 size=700x142
2026-12-02 15:51:23 UTC  CROP  P20 P20_c02.jpg scan_box=1493,2093,1671,2160 size=700x263
2026-12-02 15:53:30 UTC  APPLY  places=16 changed=13 page_sha256=feece5e5f1a96f9f0d4c827efbbdf4c0d3322df85bc9511ba96dba4aae07715a answers_sha256=e7435d0dcdf8c8f088e1609c3ff477c9d950a834b6280818c7f1f061296c5d98 unknown_commands=0
2026-12-02 15:53:30 UTC  DONE  all conditions hold
```
