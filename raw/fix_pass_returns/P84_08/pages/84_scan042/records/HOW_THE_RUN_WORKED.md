# How the run worked: P84_08_84_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_08_84_042

Page: cote 84, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:41 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=6
2026-12-02 08:05:19 UTC  CROP  P01 P01_c01.jpg scan_box=735,134,937,228 size=700x326
2026-12-02 08:05:19 UTC  CROP  P01 P01_c02.jpg scan_box=870,172,1199,292 size=700x255
2026-12-02 08:05:20 UTC  CROP  P01 P01_c03.jpg scan_box=1074,107,1510,204 size=700x156
2026-12-02 08:05:20 UTC  CROP  P02 P02_c01.jpg scan_box=1404,381,1671,476 size=700x249
2026-12-02 08:05:21 UTC  CROP  P03 P03_c01.jpg scan_box=649,737,1091,814 size=700x122
2026-12-02 08:05:21 UTC  CROP  P03 P03_c02.jpg scan_box=500,627,672,730 size=700x419
2026-12-02 08:05:21 UTC  CROP  P05 P05_c01.jpg scan_box=1070,974,1191,1027 size=700x307
2026-12-02 08:05:22 UTC  CROP  P06 P06_c01.jpg scan_box=586,1114,872,1181 size=700x164
2026-12-02 08:06:12 UTC  READINGS  places=5 letters=10 seen_sha256=b3132243532b49117a652cbe4f05369d7c35b7a2bf4d7c87408a2e6ff6049653
2026-12-02 08:07:12 UTC  APPLY  places=5 changed=3 page_sha256=1a09b3543c124f35aa51003337bd1a9b279dc4559cb53864d83cedd1d8a5a643 answers_sha256=e2afa53d038295548abf4c5ca8831434d015e60e9019bdd36c021e8c186436db unknown_commands=0
2026-12-02 08:07:12 UTC  DONE  all conditions hold
2026-12-02 08:37:22 UTC  DONE  all conditions hold
```
