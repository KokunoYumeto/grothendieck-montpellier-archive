# How the run worked: Q158_04_158_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_04_158_023

Page: cote 158, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:49:33 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-02 12:52:09 UTC  CROP  P01 P01_c01.jpg scan_box=461,250,847,369 size=700x216
2026-12-02 12:52:10 UTC  CROP  P01 P01_c02.jpg scan_box=1114,223,1655,419 size=700x254
2026-12-02 12:52:10 UTC  CROP  P02 P02_c01.jpg scan_box=773,553,1045,653 size=700x257 on=G02
2026-12-02 12:52:11 UTC  CROP  P04 P04_c01.jpg scan_box=248,953,534,1064 size=700x272
2026-12-02 12:52:11 UTC  CROP  P05 P05_c01.jpg scan_box=663,901,886,1055 size=700x483
2026-12-02 12:52:12 UTC  CROP  P06 P06_c01.jpg scan_box=709,1292,1127,1512 size=700x368
2026-12-02 12:52:12 UTC  CROP  P07 P07_c01.jpg scan_box=523,1609,818,1767 size=700x375
2026-12-02 12:52:13 UTC  CROP  P07 P07_c02.jpg scan_box=871,1581,1101,1789 size=700x633
2026-12-02 12:53:42 UTC  READINGS  places=6 letters=12 seen_sha256=46e891805df712adaa98680d38e53d53e430ca9c5307d4cc47974c0c8f056f5a
2026-12-02 12:55:03 UTC  CROP  P01 P01_c03.jpg scan_box=1355,326,1493,417 size=700x462
2026-12-02 12:55:04 UTC  CROP  P08 P08_c01.jpg scan_box=47,111,352,256 size=700x333 on=page.jpg
2026-12-02 12:58:09 UTC  APPLY  places=6 changed=1 page_sha256=5b58088f6ba82757375b55e0a7557855c2454fa1b435ff41e5296b01de51f4e0 answers_sha256=0506558abaa81e63ba5789d882c6aab1c421209216e75defaff9411c6c18df6f unknown_commands=1
2026-12-02 12:58:10 UTC  DONE  all conditions hold
2026-12-02 12:59:05 UTC  APPLY  places=6 changed=1 page_sha256=a1902d57b258bd793ed8cac03bc2a07408c263504388e501b09cbc9c44bda2e2 answers_sha256=0e0fa2833d9213e7f4a4560028726c1b8278797ebfeecbdb0ac464ac42cc7927 unknown_commands=0
2026-12-02 12:59:05 UTC  DONE  all conditions hold
2026-12-02 13:01:24 UTC  DONE  all conditions hold
```
