# How the run worked: Q76_09_76_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_09_76_052

Page: cote 76, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 10:02:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:42:04 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=25
2026-12-02 09:42:55 UTC  CROP  P01 P01_c01.jpg scan_box=241,22,369,105 size=700x454
2026-12-02 09:42:55 UTC  CROP  P02 P02_c01.jpg scan_box=248,101,372,176 size=700x423
2026-12-02 09:42:56 UTC  CROP  P03 P03_c01.jpg scan_box=653,106,805,157 size=700x235
2026-12-02 09:42:56 UTC  CROP  P04 P04_c01.jpg scan_box=1027,79,1163,149 size=700x360
2026-12-02 09:42:56 UTC  CROP  P05 P05_c01.jpg scan_box=703,189,922,259 size=700x224
2026-12-02 09:42:56 UTC  CROP  P06 P06_c01.jpg scan_box=1023,216,1287,277 size=700x162
2026-12-02 09:42:56 UTC  CROP  P07 P07_c01.jpg scan_box=1131,341,1249,411 size=700x415
2026-12-02 09:42:56 UTC  CROP  P08 P08_c01.jpg scan_box=569,428,845,516 size=700x223
2026-12-02 09:42:57 UTC  CROP  P09 P09_c01.jpg scan_box=586,509,1198,596 size=700x100
2026-12-02 09:42:57 UTC  CROP  P11 P11_c01.jpg scan_box=835,1154,1069,1236 size=700x245
2026-12-02 09:42:57 UTC  CROP  P14 P14_c01.jpg scan_box=740,1411,982,1512 size=700x292
2026-12-02 09:42:57 UTC  CROP  P16 P16_c01.jpg scan_box=307,1530,462,1600 size=700x316
2026-12-02 09:42:57 UTC  CROP  P17 P17_c01.jpg scan_box=809,1508,1024,1584 size=700x247
2026-12-02 09:42:57 UTC  CROP  P19 P19_c01.jpg scan_box=431,1588,525,1666 size=700x581
2026-12-02 09:42:57 UTC  CROP  P21 P21_c01.jpg scan_box=554,2004,807,2086 size=700x227
2026-12-02 09:42:58 UTC  CROP  P25 P25_c01.jpg scan_box=729,2239,876,2303 size=700x305
2026-12-02 09:42:58 UTC  CROP  P25 P25_c02.jpg scan_box=1114,2216,1319,2290 size=700x253
2026-12-02 09:44:07 UTC  READINGS  places=17 letters=33 seen_sha256=705d36edeb0ff2815f386e29d94b6aeb2452a29f9aac6afed6fe7b3e7ab9de4c
2026-12-02 09:46:21 UTC  APPLY  places=17 changed=9 page_sha256=e8962d003f49ca1c25b5ce0346b6d762dbdccad9418bfbbf1dc583cc80d6d636 answers_sha256=330c9670328a643e455d40732066139e4773f1748ee4b3cdd6b4874f5042c7ca unknown_commands=0
2026-12-02 09:46:21 UTC  DONE  all conditions hold
2026-12-02 10:02:08 UTC  DONE  all conditions hold
```
