# How the run worked: Q33_02_33_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_02_33_030

Page: cote 33, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:27 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-02 11:31:02 UTC  CROP  P01 P01_c01.jpg scan_box=616,228,796,328 size=700x389
2026-12-02 11:31:02 UTC  CROP  P02 P02_c01.jpg scan_box=635,438,772,529 size=700x465
2026-12-02 11:31:02 UTC  CROP  P03 P03_c01.jpg scan_box=228,617,700,731 size=700x169
2026-12-02 11:31:03 UTC  CROP  P04 P04_c01.jpg scan_box=1023,834,1160,930 size=700x491
2026-12-02 11:31:03 UTC  CROP  P06 P06_c01.jpg scan_box=1107,1095,1566,1243 size=700x226 on=page.jpg
2026-12-02 11:31:03 UTC  CROP  P06 P06_c02.jpg scan_box=994,1268,1119,1373 size=700x588
2026-12-02 11:31:03 UTC  CROP  P06 P06_c03.jpg scan_box=609,1245,691,1320 size=700x640
2026-12-02 11:31:03 UTC  CROP  X01 X01_c01.jpg scan_box=174,30,663,174 size=700x206 on=page.jpg
2026-12-02 11:31:24 UTC  CROP  P06 P06_c04.jpg scan_box=1183,1260,1502,1379 size=700x261
2026-12-02 11:31:43 UTC  READINGS  places=6 letters=11 seen_sha256=da469aeb713980d68fb40f97819ad9195bbb2b4a2540116abad7a92cb586e10a
2026-12-02 11:32:20 UTC  APPLY  places=6 changed=3 page_sha256=cc562653cde3433db1aa6287e54180fbe144156b2a9cdf3f66718a81e88f9a6b answers_sha256=dcc057ff72c41fc3ae20eb3799e4ba89ec2b6822413705018649734c2f35f9a5 unknown_commands=0
2026-12-02 11:32:20 UTC  DONE  all conditions hold
2026-12-02 12:08:45 UTC  DONE  all conditions hold
```
