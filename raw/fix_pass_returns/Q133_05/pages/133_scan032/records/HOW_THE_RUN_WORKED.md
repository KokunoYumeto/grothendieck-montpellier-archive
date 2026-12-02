# How the run worked: Q133_05_133_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_05_133_032

Page: cote 133, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 19:38:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:59 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=19
2026-12-02 19:33:10 UTC  CROP  P02 P02_c01.jpg scan_box=177,217,348,313 size=700x393
2026-12-02 19:33:11 UTC  CROP  P05 P05_c01.jpg scan_box=593,680,925,770 size=700x190
2026-12-02 19:33:11 UTC  CROP  P06 P06_c01.jpg scan_box=619,754,926,842 size=700x201
2026-12-02 19:33:11 UTC  CROP  P07 P07_c01.jpg scan_box=1082,747,1505,839 size=700x152
2026-12-02 19:33:12 UTC  CROP  P08 P08_c01.jpg scan_box=710,872,1101,961 size=700x159
2026-12-02 19:33:13 UTC  CROP  P09 P09_c01.jpg scan_box=829,970,983,1058 size=700x400
2026-12-02 19:33:13 UTC  CROP  P10 P10_c01.jpg scan_box=441,1061,586,1165 size=700x502
2026-12-02 19:33:14 UTC  CROP  P11 P11_c01.jpg scan_box=478,1142,563,1243 size=589x700
2026-12-02 19:33:14 UTC  CROP  P12 P12_c01.jpg scan_box=336,1303,719,1371 size=700x124
2026-12-02 19:33:15 UTC  CROP  P13 P13_c01.jpg scan_box=289,1359,488,1461 size=700x359
2026-12-02 19:33:16 UTC  CROP  P14 P14_c01.jpg scan_box=905,1347,1262,1442 size=700x186
2026-12-02 19:33:17 UTC  CROP  P15 P15_c01.jpg scan_box=1430,1839,1596,1951 size=700x472
2026-12-02 19:33:17 UTC  CROP  P16 P16_c01.jpg scan_box=254,1983,559,2067 size=700x193
2026-12-02 19:33:18 UTC  CROP  P17 P17_c01.jpg scan_box=1308,1953,1644,2081 size=700x267
2026-12-02 19:33:19 UTC  CROP  P18 P18_c01.jpg scan_box=1195,2074,1558,2177 size=700x199
2026-12-02 19:33:19 UTC  CROP  P19 P19_c01.jpg scan_box=1212,2255,1665,2354 size=700x153
2026-12-02 19:35:04 UTC  READINGS  places=18 letters=36 seen_sha256=b32c3d97feeaab0ad025cfd3a3b5a7d76fe7249d4d8b6106d1505acc7df90c45
2026-12-02 19:36:07 UTC  CROP  P19 P19_c02.jpg scan_box=1482,2265,1657,2323 size=700x232
2026-12-02 19:36:07 UTC  CROP  P04 P04_c01.jpg scan_box=1241,622,1523,716 size=700x233
2026-12-02 19:38:04 UTC  APPLY  places=18 changed=4 page_sha256=e81f20ec6796fef89f9ea361d4135caf71f5332fd1f43b63ed1dd2316e0335e1 answers_sha256=c7452be72855368213827c0966591dd2e0067fb5a98626e317f888a09b88d90c unknown_commands=0
2026-12-02 19:38:05 UTC  DONE  all conditions hold
```
