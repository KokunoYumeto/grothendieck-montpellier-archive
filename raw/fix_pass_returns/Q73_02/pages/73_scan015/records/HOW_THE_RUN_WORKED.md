# How the run worked: Q73_02_73_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_02_73_015

Page: cote 73, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:59 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=10
2026-12-02 13:16:17 UTC  CROP  P01 P01_c01.jpg scan_box=729,147,814,214 size=700x552
2026-12-02 13:16:17 UTC  CROP  P02 P02_c01.jpg scan_box=269,441,694,552 size=700x183
2026-12-02 13:16:17 UTC  CROP  P03 P03_c01.jpg scan_box=125,685,491,785 size=700x191
2026-12-02 13:16:18 UTC  CROP  P03 P03_c02.jpg scan_box=662,720,1248,869 size=700x178
2026-12-02 13:16:18 UTC  CROP  P04 P04_c01.jpg scan_box=420,1011,707,1119 size=700x263
2026-12-02 13:16:18 UTC  CROP  P04 P04_c02.jpg scan_box=876,902,1154,987 size=700x214
2026-12-02 13:16:18 UTC  CROP  P07 P07_c01.jpg scan_box=992,1181,1122,1283 size=700x549
2026-12-02 13:16:19 UTC  CROP  P08 P08_c01.jpg scan_box=558,1275,686,1343 size=700x372
2026-12-02 13:16:19 UTC  CROP  P08 P08_c02.jpg scan_box=1037,1337,1355,1442 size=700x231
2026-12-02 13:16:19 UTC  CROP  P09 P09_c01.jpg scan_box=118,1468,517,1590 size=700x214
2026-12-02 13:16:19 UTC  CROP  P09 P09_c02.jpg scan_box=1340,1565,1670,1712 size=700x312
2026-12-02 13:16:19 UTC  CROP  P10 P10_c01.jpg scan_box=191,1727,425,1841 size=700x341 on=G03
2026-12-02 13:16:20 UTC  CROP  P10 P10_c02.jpg scan_box=16,1935,273,2074 size=700x379
2026-12-02 13:16:20 UTC  CROP  P10 P10_c03.jpg scan_box=271,1931,584,2073 size=700x318
2026-12-02 13:16:20 UTC  CROP  P10 P10_c04.jpg scan_box=196,1799,737,1936 size=700x177
2026-12-02 13:18:20 UTC  READINGS  places=8 letters=16 seen_sha256=9dd80936c01ae8e37b87e0c5ff286ad7c0eaf4a956f0e194451865b1f0135735
2026-12-02 13:21:52 UTC  APPLY  places=8 changed=7 page_sha256=79db8a834d4bbf3448e3eb2ff62ce9a3327c87bf3984cf6e60df08a45172c1f9 answers_sha256=4f8fd989c0394d6d63d5c4a9d81a8c0a0ef029a9157f575489825b21af963d16 unknown_commands=0
2026-12-02 13:21:52 UTC  DONE  all conditions hold
2026-12-02 13:25:30 UTC  DONE  all conditions hold
2026-12-02 13:26:16 UTC  DONE  all conditions hold
2026-12-02 13:27:10 UTC  DONE  all conditions hold
```
