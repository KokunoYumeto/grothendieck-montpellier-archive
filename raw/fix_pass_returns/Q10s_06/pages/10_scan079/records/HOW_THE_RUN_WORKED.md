# How the run worked: Q10s_06_10_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_06_10_079

Page: cote 10, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:15 UTC  PLACES  places=15 pictures=6 his=1 placed_by_map=34
2026-12-02 15:55:59 UTC  CROP  P01 P01_c01.jpg scan_box=335,111,483,171 size=700x284
2026-12-02 15:55:59 UTC  CROP  P03 P03_c01.jpg scan_box=332,395,397,456 size=700x657
2026-12-02 15:56:00 UTC  CROP  P04 P04_c01.jpg scan_box=914,450,1097,525 size=700x287
2026-12-02 15:56:00 UTC  CROP  P04 P04_c02.jpg scan_box=1308,461,1625,535 size=700x163
2026-12-02 15:56:00 UTC  CROP  P10 P10_c01.jpg scan_box=1171,866,1276,928 size=700x413
2026-12-02 15:56:00 UTC  CROP  P11 P11_c01.jpg scan_box=1411,1008,1648,1067 size=700x174
2026-12-02 15:56:00 UTC  CROP  P13 P13_c01.jpg scan_box=332,1130,511,1193 size=700x246
2026-12-02 15:56:00 UTC  CROP  P15 P15_c01.jpg scan_box=1423,1199,1667,1272 size=700x209
2026-12-02 15:56:01 UTC  CROP  P19 P19_c01.jpg scan_box=746,1408,858,1468 size=700x375
2026-12-02 15:56:01 UTC  CROP  P21 P21_c01.jpg scan_box=786,1469,882,1534 size=700x474
2026-12-02 15:56:01 UTC  CROP  P22 P22_c01.jpg scan_box=1161,1466,1420,1529 size=700x170
2026-12-02 15:56:01 UTC  CROP  P25 P25_c01.jpg scan_box=325,1601,411,1660 size=700x480
2026-12-02 15:56:01 UTC  CROP  P26 P26_c01.jpg scan_box=267,1669,345,1736 size=700x601
2026-12-02 15:56:01 UTC  CROP  P27 P27_c01.jpg scan_box=483,1671,795,1733 size=700x139
2026-12-02 15:56:02 UTC  CROP  P29 P29_c01.jpg scan_box=1011,1803,1111,1870 size=700x469
2026-12-02 15:56:02 UTC  CROP  P34 P34_c01.jpg scan_box=839,1995,897,2057 size=655x700
2026-12-02 15:57:16 UTC  READINGS  places=15 letters=16 seen_sha256=f65c53d44a1b4dee2edd698405c655685dff38bd49b012d005e5d04e19cd7330
2026-12-02 15:58:17 UTC  CROP  P04 P04_c03.jpg scan_box=265,462,321,534 size=544x700
2026-12-02 15:59:34 UTC  APPLY  places=15 changed=14 page_sha256=708beeaef590b41feeb304b8431fea929f9572a5db113be5b5bee1df544b4b98 answers_sha256=df02d6f21d1dc641fea4f79103430cea1185179549bf186692d9298d10907416 unknown_commands=0
2026-12-02 15:59:34 UTC  DONE  all conditions hold
```
