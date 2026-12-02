# How the run worked: Q12s_05_12_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_05_12_078

Page: cote 12, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:47 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=8
2026-12-02 15:41:06 UTC  CROP  P01 P01_c01.jpg scan_box=223,132,546,221 size=700x193
2026-12-02 15:41:06 UTC  CROP  P04 P04_c01.jpg scan_box=400,228,522,292 size=700x367
2026-12-02 15:41:07 UTC  CROP  P05 P05_c01.jpg scan_box=702,244,791,276 size=700x252
2026-12-02 15:41:07 UTC  CROP  P08 P08_c01.jpg scan_box=1056,598,1140,704 size=555x700
2026-12-02 15:41:07 UTC  CROP  P08 P08_c02.jpg scan_box=1580,559,1674,653 size=700x700
2026-12-02 15:41:07 UTC  CROP  P08 P08_c03.jpg scan_box=638,718,776,811 size=700x472
2026-12-02 15:42:12 UTC  READINGS  places=4 letters=5 seen_sha256=11babec15f9ee11ae6a7ee97008251e0b6bdc83afced9d53e89dff02e278798a
2026-12-02 15:45:33 UTC  APPLY  places=4 changed=3 page_sha256=9198ccdce4b1234cdf714056b1d08e915f2c1214b014600006c1a6e63ca52ef5 answers_sha256=d93d8a13b6bcd06488de604effba952941d4be75d800e0bbf01d624aab333bfb unknown_commands=0
2026-12-02 15:45:34 UTC  DONE  all conditions hold
```
