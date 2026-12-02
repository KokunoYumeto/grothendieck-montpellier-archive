# How the run worked: Q87_07_87_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_07_87_041

Page: cote 87, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:15:50 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=6
2026-12-02 13:17:39 UTC  CROP  P01 P01_c01.jpg scan_box=852,37,1260,181 size=700x247
2026-12-02 13:17:39 UTC  CROP  P01 P01_c02.jpg scan_box=1144,127,1576,256 size=700x209
2026-12-02 13:17:39 UTC  CROP  P01 P01_c03.jpg scan_box=181,387,454,512 size=700x321
2026-12-02 13:17:39 UTC  CROP  P04 P04_c01.jpg scan_box=1227,1202,1564,1286 size=700x174
2026-12-02 13:17:39 UTC  CROP  P06 P06_c01.jpg scan_box=754,1330,897,1415 size=700x416
2026-12-02 13:17:40 UTC  CROP  X01 X01_c01.jpg scan_box=1085,1226,1201,1330 size=700x628 on=G02
2026-12-02 13:19:32 UTC  READINGS  places=7 letters=14 seen_sha256=4ae5d196633c55e5b7e02406d8bb7f36ff72c5b2c279f479974c3f3969ed28c9
2026-12-02 13:21:13 UTC  CROP  P07 P07_c01.jpg scan_box=1237,42,1484,124 size=700x232 on=G01
2026-12-02 13:21:13 UTC  CROP  P08 P08_c01.jpg scan_box=1226,123,1575,192 size=700x138 on=G01
2026-12-02 13:21:13 UTC  CROP  P09 P09_c01.jpg scan_box=1141,195,1563,256 size=700x101 on=G01
2026-12-02 13:26:57 UTC  APPLY  places=7 changed=2 page_sha256=7e23017a66748280824058e10dc56e3b6905db8d481d721cdc9b44b7c8d17002 answers_sha256=5986f8d0f6c328f54612f11cd0fa2db8b4a1694d039a4da5755ca85ca1c6792e unknown_commands=0
2026-12-02 13:26:57 UTC  DONE  all conditions hold
2026-12-02 13:30:09 UTC  DONE  all conditions hold
```
