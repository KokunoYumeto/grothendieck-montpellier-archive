# How the run worked: Q60_03_60_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_03_60_057

Page: cote 60, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x0.90)).

## The log

```
2026-12-02 12:48:35 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-02 12:50:05 UTC  CROP  P02 P02_c01.jpg scan_box=284,175,426,264 size=700x439
2026-12-02 12:50:05 UTC  CROP  P03 P03_c01.jpg scan_box=612,287,832,401 size=700x363
2026-12-02 12:50:05 UTC  CROP  P03 P03_c02.jpg scan_box=929,287,1193,394 size=700x284
2026-12-02 12:50:05 UTC  CROP  P04 P04_c01.jpg scan_box=723,489,926,600 size=700x383
2026-12-02 12:50:06 UTC  CROP  P04 P04_c02.jpg scan_box=492,597,913,713 size=700x193
2026-12-02 12:50:06 UTC  CROP  P05 P05_c01.jpg scan_box=173,824,623,995 size=700x266
2026-12-02 12:50:06 UTC  CROP  P05 P05_c02.jpg scan_box=977,775,1277,894 size=700x278
2026-12-02 12:50:06 UTC  CROP  P06 P06_c01.jpg scan_box=245,983,734,1219 size=700x338
2026-12-02 12:50:06 UTC  CROP  P06 P06_c02.jpg scan_box=916,961,1123,1119 size=700x534
2026-12-02 12:50:07 UTC  CROP  P07 P07_c01.jpg scan_box=1032,1389,1609,1582 size=700x234
2026-12-02 12:50:07 UTC  CROP  P07 P07_c02.jpg scan_box=294,1618,576,1794 size=700x437
2026-12-02 12:50:07 UTC  CROP  P07 P07_c03.jpg scan_box=935,1624,1406,1937 size=700x465
2026-12-02 12:51:16 UTC  CROP  P07 P07_c04.jpg scan_box=306,1835,934,1962 size=700x142
2026-12-02 12:51:38 UTC  READINGS  places=7 letters=9 seen_sha256=120dbafef7bd31387aebee97cc13384e340e3f973ac896c4c9c5f02777a60965
2026-12-02 12:54:49 UTC  APPLY  places=7 changed=7 page_sha256=4053079dd849b3f371110e6b7e583a6709a055cd592e9707712a6383251d7799 answers_sha256=2cb6be03ef5c4bc34c7bc9c473ab03ec01755d3325f2c63fb9baa50dbadccbd1 unknown_commands=0
2026-12-02 12:54:50 UTC  DONE  all conditions hold
2026-12-02 12:57:45 UTC  DONE  all conditions hold
```
