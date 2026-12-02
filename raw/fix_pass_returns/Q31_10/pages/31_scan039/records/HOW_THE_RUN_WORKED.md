# How the run worked: Q31_10_31_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_10_31_039

Page: cote 31, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:24:42 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=25
2026-12-02 13:25:47 UTC  CROP  P01 P01_c01.jpg scan_box=585,276,1127,372 size=700x124
2026-12-02 13:25:47 UTC  CROP  P04 P04_c01.jpg scan_box=1186,462,1418,539 size=700x232
2026-12-02 13:25:47 UTC  CROP  P07 P07_c01.jpg scan_box=500,645,874,741 size=700x180 on=G01
2026-12-02 13:25:48 UTC  CROP  P13 P13_c01.jpg scan_box=1187,779,1329,855 size=700x375
2026-12-02 13:25:48 UTC  CROP  P14 P14_c01.jpg scan_box=1317,768,1496,841 size=700x285
2026-12-02 13:25:48 UTC  CROP  P16 P16_c01.jpg scan_box=501,1051,704,1140 size=700x307
2026-12-02 13:25:48 UTC  CROP  P17 P17_c01.jpg scan_box=801,1039,937,1134 size=700x489
2026-12-02 13:25:48 UTC  CROP  P19 P19_c01.jpg scan_box=1410,1064,1508,1154 size=700x643
2026-12-02 13:25:48 UTC  CROP  P20 P20_c01.jpg scan_box=18,1264,345,1368 size=700x223
2026-12-02 13:25:48 UTC  CROP  P22 P22_c01.jpg scan_box=491,1324,653,1399 size=700x324
2026-12-02 13:25:49 UTC  CROP  P24 P24_c01.jpg scan_box=331,1503,453,1567 size=700x367
2026-12-02 13:27:05 UTC  READINGS  places=11 letters=21 seen_sha256=643eedaefc4b250df9f55c25ce48e705cca6a21f15a571b108fcea0863512b65
2026-12-02 13:29:35 UTC  APPLY  places=11 changed=5 page_sha256=4d29354afe0a1b587f9d4adf9ad32c11ab92f9da66f7dd77e59e3dc451dff273 answers_sha256=33b1d75c4d7c151696b49f82364a69f514b7dae19f9390ac196f97c8b33f13e9 unknown_commands=0
2026-12-02 13:29:35 UTC  DONE  all conditions hold
2026-12-02 13:33:33 UTC  APPLY  places=11 changed=5 page_sha256=4d29354afe0a1b587f9d4adf9ad32c11ab92f9da66f7dd77e59e3dc451dff273 answers_sha256=2fa1771239ec55cacb5d859dea61e4149cccac865e724629fe9ceeec899aa5d5 unknown_commands=0
2026-12-02 13:33:34 UTC  DONE  all conditions hold
2026-12-02 13:34:32 UTC  DONE  all conditions hold
2026-12-02 13:35:00 UTC  DONE  all conditions hold
```
