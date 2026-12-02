# How the run worked: Q100_06_100_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_06_100_033

Page: cote 100, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: X01 (none (G03 x0.86)).

## The log

```
2026-12-02 08:35:33 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=33
2026-12-02 08:37:56 UTC  CROP  P02 P02_c01.jpg scan_box=361,164,561,271 size=700x374
2026-12-02 08:37:56 UTC  CROP  P02 P02_c02.jpg scan_box=737,111,946,182 size=700x238
2026-12-02 08:37:56 UTC  CROP  P03 P03_c01.jpg scan_box=507,289,845,376 size=700x180
2026-12-02 08:37:57 UTC  CROP  P04 P04_c01.jpg scan_box=528,363,846,446 size=700x183
2026-12-02 08:37:57 UTC  CROP  P05 P05_c01.jpg scan_box=1029,473,1162,543 size=700x368
2026-12-02 08:37:57 UTC  CROP  P07 P07_c01.jpg scan_box=677,548,871,623 size=700x271
2026-12-02 08:37:57 UTC  CROP  P10 P10_c01.jpg scan_box=815,606,1389,689 size=700x101
2026-12-02 08:37:57 UTC  CROP  P10 P10_c02.jpg scan_box=1363,581,1631,652 size=700x185
2026-12-02 08:37:58 UTC  CROP  P11 P11_c01.jpg scan_box=294,757,394,844 size=700x609
2026-12-02 08:37:58 UTC  CROP  P12 P12_c01.jpg scan_box=551,795,850,900 size=700x246
2026-12-02 08:37:58 UTC  CROP  P13 P13_c01.jpg scan_box=583,936,1095,1034 size=700x134
2026-12-02 08:37:58 UTC  CROP  P14 P14_c01.jpg scan_box=1203,1040,1417,1104 size=700x209
2026-12-02 08:37:58 UTC  CROP  P15 P15_c01.jpg scan_box=911,1094,1228,1193 size=700x219
2026-12-02 08:37:59 UTC  CROP  P16 P16_c01.jpg scan_box=665,1228,995,1337 size=700x231
2026-12-02 08:37:59 UTC  CROP  P17 P17_c01.jpg scan_box=297,1359,446,1419 size=700x282
2026-12-02 08:37:59 UTC  CROP  P25 P25_c01.jpg scan_box=285,1932,457,1994 size=700x252
2026-12-02 08:37:59 UTC  CROP  P26 P26_c01.jpg scan_box=459,1891,985,1987 size=700x128
2026-12-02 08:37:59 UTC  CROP  P27 P27_c01.jpg scan_box=971,1872,1088,1979 size=700x640
2026-12-02 08:38:00 UTC  CROP  P28 P28_c01.jpg scan_box=1384,1867,1471,1934 size=700x539
2026-12-02 08:38:00 UTC  CROP  P29 P29_c01.jpg scan_box=1477,1858,1643,1935 size=700x325
2026-12-02 08:38:00 UTC  CROP  P30 P30_c01.jpg scan_box=885,1972,1028,2043 size=700x348
2026-12-02 08:38:00 UTC  CROP  P33 P33_c01.jpg scan_box=1438,2027,1550,2096 size=700x431
2026-12-02 08:39:02 UTC  CROP  P04 P04_c02.jpg scan_box=1083,357,1617,429 size=700x94
2026-12-02 08:39:44 UTC  READINGS  places=20 letters=39 seen_sha256=9d94cbd531ebe2e747f4a8d57e27f7fe588990f67e1aa342160cc9e3ec4b8b9b
2026-12-02 08:40:49 UTC  CROP  P04 P04_c03.jpg scan_box=1343,352,1668,421 size=700x149
2026-12-02 08:40:49 UTC  CROP  X02 X02_c01.jpg scan_box=595,1767,893,1855 size=700x207 on=G04
2026-12-02 08:40:49 UTC  CROP  X03 X03_c01.jpg scan_box=331,2069,767,2146 size=700x124 on=G04
2026-12-02 08:44:43 UTC  APPLY  places=20 changed=10 page_sha256=a7ba52d501299b0ece5d6eca1589c88066310e39c741666c74bcafabbc51f519 answers_sha256=ee8baa2ee297cf539d71266beaedd613412ad4e223ed2355e994ea7177d142ab unknown_commands=0
2026-12-02 08:44:43 UTC  DONE  all conditions hold
2026-12-02 09:18:27 UTC  APPLY  places=20 changed=10 page_sha256=11519a32d949ab3ed2b1680d1c23c8ba84cdaa2e7fb862c611c88c5703a6608f answers_sha256=d076d7f06cea2c25eea36116b793df83715ed635d0320cd78aececd1a9553b3a unknown_commands=0
2026-12-02 09:18:28 UTC  DONE  all conditions hold
2026-12-02 09:19:55 UTC  DONE  all conditions hold
```
