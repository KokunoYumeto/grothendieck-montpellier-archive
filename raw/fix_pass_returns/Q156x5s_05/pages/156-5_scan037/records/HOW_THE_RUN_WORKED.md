# How the run worked: Q156x5s_05_156-5_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_05_156-5_037

Page: cote 156-5, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:11 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-02 15:47:57 UTC  CROP  P01 P01_c01.jpg scan_box=571,368,946,616 size=700x463
2026-12-02 15:47:57 UTC  CROP  P02 P02_c01.jpg scan_box=281,669,604,797 size=700x277
2026-12-02 15:47:58 UTC  CROP  P03 P03_c01.jpg scan_box=1072,960,1643,1108 size=700x181 on=page.jpg
2026-12-02 15:47:58 UTC  CROP  P04 P04_c01.jpg scan_box=1123,1283,1491,1437 size=700x293
2026-12-02 15:47:58 UTC  CROP  P05 P05_c01.jpg scan_box=1090,1428,1288,1512 size=700x297
2026-12-02 15:47:58 UTC  CROP  P06 P06_c01.jpg scan_box=528,1890,1002,1968 size=700x115
2026-12-02 15:47:58 UTC  CROP  P07 P07_c01.jpg scan_box=1305,2026,1651,2106 size=700x162
2026-12-02 15:47:58 UTC  CROP  P08 P08_c01.jpg scan_box=847,2199,1006,2256 size=700x251
2026-12-02 15:47:59 UTC  CROP  P09 P09_c01.jpg scan_box=504,2266,658,2331 size=700x295
2026-12-02 15:47:59 UTC  CROP  P10 P10_c01.jpg scan_box=636,2228,1149,2314 size=700x117
2026-12-02 15:47:59 UTC  CROP  P10 P10_c02.jpg scan_box=1172,2223,1567,2294 size=700x126
2026-12-02 15:47:59 UTC  CROP  X01 X01_c01.jpg scan_box=1351,2196,1426,2251 size=700x513 on=G04
2026-12-02 15:48:41 UTC  CROP  P07 P07_c02.jpg scan_box=1512,2031,1584,2096 size=700x632
2026-12-02 15:48:41 UTC  CROP  P10 P10_c03.jpg scan_box=961,2230,1165,2299 size=700x237
2026-12-02 15:49:34 UTC  READINGS  places=10 letters=18 seen_sha256=de710b7597db53b9cca601e076d0229285d52b77327e7b9bca6d594b642af124
2026-12-02 15:51:50 UTC  APPLY  places=10 changed=4 page_sha256=c325c8b93cadd24d12bb072acd33f70e010478bd9bb13228f78599de0007bac5 answers_sha256=1acd382f615d6013cafe8fadc64ac7d07b593074d3e06949c4048a4de6258c5b unknown_commands=0
2026-12-02 15:51:50 UTC  DONE  all conditions hold
```
