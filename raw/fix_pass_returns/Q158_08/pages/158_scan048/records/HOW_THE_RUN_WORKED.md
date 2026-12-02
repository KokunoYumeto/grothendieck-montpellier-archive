# How the run worked: Q158_08_158_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_08_158_048

Page: cote 158, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:13 UTC.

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
| a letter | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:56 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=6
2026-12-02 12:03:02 UTC  CROP  P01 P01_c01.jpg scan_box=430,125,566,230 size=700x540
2026-12-02 12:03:02 UTC  CROP  P02 P02_c01.jpg scan_box=599,248,1034,350 size=700x164
2026-12-02 12:03:02 UTC  CROP  P03 P03_c01.jpg scan_box=1170,281,1565,460 size=700x317
2026-12-02 12:03:02 UTC  CROP  P03 P03_c02.jpg scan_box=891,528,1362,790 size=700x389
2026-12-02 12:03:03 UTC  CROP  P04 P04_c01.jpg scan_box=493,899,756,1114 size=700x572
2026-12-02 12:03:03 UTC  CROP  P05 P05_c01.jpg scan_box=680,1735,1302,1883 size=700x167
2026-12-02 12:03:03 UTC  CROP  P05 P05_c02.jpg scan_box=456,1082,700,1195 size=700x324
2026-12-02 12:03:03 UTC  CROP  P06 P06_c01.jpg scan_box=459,2168,1002,2349 size=700x233
2026-12-02 12:03:03 UTC  CROP  P06 P06_c02.jpg scan_box=667,2102,869,2223 size=700x419
2026-12-02 12:04:44 UTC  READINGS  places=6 letters=12 seen_sha256=8fe8b501ed663bc47958320c7b2b10284fa7336f0c37e4cedacc957c750d7b3b
2026-12-02 12:08:11 UTC  APPLY  places=6 changed=3 page_sha256=b2c7f6d334fe81517b808ca4a080fee84a6f23854b2e2119c22ec92e8c96af5b answers_sha256=83a2ad3848bd2017edd13f864a79e9ebe792122621f9b8630760bb4ee541a705 unknown_commands=0
2026-12-02 12:08:12 UTC  DONE  all conditions hold
2026-12-02 12:10:03 UTC  APPLY  places=6 changed=3 page_sha256=b2c7f6d334fe81517b808ca4a080fee84a6f23854b2e2119c22ec92e8c96af5b answers_sha256=8e043538ea344ebfdfb22024cb2d8aba9dba67655baa4b6490465fb7d7d52e1c unknown_commands=0
2026-12-02 12:10:04 UTC  DONE  all conditions hold
2026-12-02 12:11:13 UTC  DONE  all conditions hold
```
