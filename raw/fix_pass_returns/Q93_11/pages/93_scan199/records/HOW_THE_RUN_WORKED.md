# How the run worked: Q93_11_93_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_11_93_199

Page: cote 93, scan 199. Written by tools/done.py from out/progress.log, 2026-12-02 19:35:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:30:15 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=26
2026-12-02 19:31:24 UTC  CROP  P02 P02_c01.jpg scan_box=1014,227,1300,317 size=700x220
2026-12-02 19:31:24 UTC  CROP  P02 P02_c02.jpg scan_box=274,213,583,318 size=700x238
2026-12-02 19:31:25 UTC  CROP  P03 P03_c01.jpg scan_box=576,361,787,435 size=700x245
2026-12-02 19:31:26 UTC  CROP  P05 P05_c01.jpg scan_box=689,426,1160,514 size=700x131
2026-12-02 19:31:26 UTC  CROP  P06 P06_c01.jpg scan_box=708,565,819,630 size=700x410
2026-12-02 19:31:27 UTC  CROP  P10 P10_c01.jpg scan_box=462,925,625,1024 size=700x425
2026-12-02 19:31:29 UTC  CROP  P12 P12_c01.jpg scan_box=1214,894,1328,989 size=700x583
2026-12-02 19:31:30 UTC  CROP  P13 P13_c01.jpg scan_box=1393,881,1620,989 size=700x333
2026-12-02 19:31:31 UTC  CROP  P14 P14_c01.jpg scan_box=832,1008,996,1080 size=700x307
2026-12-02 19:31:32 UTC  CROP  P20 P20_c01.jpg scan_box=973,1468,1144,1543 size=700x307
2026-12-02 19:31:33 UTC  CROP  P22 P22_c01.jpg scan_box=297,1691,463,1767 size=700x320
2026-12-02 19:31:34 UTC  CROP  P23 P23_c01.jpg scan_box=730,1719,926,1825 size=700x379
2026-12-02 19:31:35 UTC  CROP  P23 P23_c02.jpg scan_box=986,1714,1130,1817 size=700x501
2026-12-02 19:32:07 UTC  CROP  P02 P02_c03.jpg scan_box=742,215,1015,315 size=700x256
2026-12-02 19:32:41 UTC  READINGS  places=11 letters=22 seen_sha256=5055425d49ec54297afe81256688e8a107644db02ce1534ae5740e4986f2d984
2026-12-02 19:34:07 UTC  CROP  P02 P02_c04.jpg scan_box=470,197,586,310 size=700x682
2026-12-02 19:35:42 UTC  APPLY  places=11 changed=3 page_sha256=25b65b6ad59a3a6c33efd09d03c02770ff6ff85699f6b4ea5dca25e7e1d198c8 answers_sha256=d890381de863cb63c161b31d2b98b899ee605830b19ab6b3197afbe3a789614b unknown_commands=0
2026-12-02 19:35:42 UTC  DONE  all conditions hold
```
