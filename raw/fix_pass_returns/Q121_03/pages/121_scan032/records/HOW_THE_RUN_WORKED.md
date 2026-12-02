# How the run worked: Q121_03_121_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_03_121_032

Page: cote 121, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:51 UTC.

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
| a letter | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:28 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=16
2026-12-02 12:58:44 UTC  CROP  P01 P01_c01.jpg scan_box=662,575,907,651 size=700x217
2026-12-02 12:58:44 UTC  CROP  P03 P03_c01.jpg scan_box=1501,645,1626,712 size=700x375
2026-12-02 12:58:44 UTC  CROP  P04 P04_c01.jpg scan_box=409,1060,769,1150 size=700x175
2026-12-02 12:58:45 UTC  CROP  P06 P06_c01.jpg scan_box=1159,1220,1543,1297 size=700x140
2026-12-02 12:58:45 UTC  CROP  P07 P07_c01.jpg scan_box=761,1284,1392,1397 size=700x125
2026-12-02 12:58:45 UTC  CROP  P09 P09_c01.jpg scan_box=1346,1482,1546,1572 size=700x315
2026-12-02 12:58:45 UTC  CROP  P10 P10_c01.jpg scan_box=557,1537,985,1685 size=700x242
2026-12-02 12:58:46 UTC  CROP  P17 P17_c01.jpg scan_box=19,1687,266,1859 size=700x487
2026-12-02 12:58:46 UTC  CROP  P17 P17_c02.jpg scan_box=19,1818,298,1987 size=700x424
2026-12-02 12:58:48 UTC  CROP  X01 X01_c01.jpg scan_box=1494,1738,1650,1817 size=700x354 on=G04
2026-12-02 13:00:44 UTC  CROP  P10 P10_c02.jpg scan_box=872,1562,922,1615 size=660x700
2026-12-02 13:01:26 UTC  READINGS  places=8 letters=16 seen_sha256=02b8803ed4aaa6bb9c25152d4441f4088594498e679d0d4f37916658a1e72118
2026-12-02 13:04:13 UTC  APPLY  places=8 changed=6 page_sha256=2a722343b4db6d57d77ba6ac7f3dec072f8cf6ce48a869130ef9424b1004d9ce answers_sha256=77a4222a77128509bfdef5435b2235d521f787879e0afe2acdba96f8dbdf0f13 unknown_commands=0
2026-12-02 13:04:13 UTC  DONE  all conditions hold
2026-12-02 13:25:51 UTC  DONE  all conditions hold
```
