# How the run worked: Q116_01_116_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q116_01_116_006

Page: cote 116, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:37 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=19
2026-12-02 12:38:33 UTC  CROP  P03 P03_c01.jpg scan_box=1374,100,1624,251 size=700x423
2026-12-02 12:38:33 UTC  CROP  P04 P04_c01.jpg scan_box=666,223,1018,511 size=700x573
2026-12-02 12:38:33 UTC  CROP  P05 P05_c01.jpg scan_box=539,395,695,507 size=700x503
2026-12-02 12:38:33 UTC  CROP  P08 P08_c01.jpg scan_box=1457,601,1681,781 size=700x562 on=page.jpg
2026-12-02 12:38:34 UTC  CROP  P09 P09_c01.jpg scan_box=234,1201,371,1333 size=700x674
2026-12-02 12:38:34 UTC  CROP  P10 P10_c01.jpg scan_box=265,1385,391,1474 size=700x494
2026-12-02 12:38:34 UTC  CROP  P14 P14_c01.jpg scan_box=239,1795,369,1893 size=700x528
2026-12-02 12:38:34 UTC  CROP  P19 P19_c01.jpg scan_box=309,2258,509,2327 size=700x242
2026-12-02 12:38:35 UTC  CROP  P01 P01_c01.jpg scan_box=573,70,880,207 size=700x312
2026-12-02 12:38:35 UTC  CROP  P06 P06_c01.jpg scan_box=550,651,1094,786 size=700x174
2026-12-02 12:39:48 UTC  CROP  P02 P02_c01.jpg scan_box=1011,42,1374,260 size=700x420
2026-12-02 12:40:17 UTC  READINGS  places=8 letters=14 seen_sha256=5f5f123dd8ea6fe8588fd411c58c89c85aa19d4acc8d061df519789387b7c464
2026-12-02 12:42:24 UTC  APPLY  places=8 changed=4 page_sha256=7ba8b49b65f01d14d442169d83724c8416327ca07517ad7d64d0c16ca7490e73 answers_sha256=9ca70fc0d77d68b75be64a31e1acd5f0ebf7b83846d87b2b206c2109f5a47de7 unknown_commands=0
2026-12-02 12:42:24 UTC  DONE  all conditions hold
2026-12-02 12:55:20 UTC  DONE  all conditions hold
2026-12-02 13:01:44 UTC  DONE  all conditions hold
```
