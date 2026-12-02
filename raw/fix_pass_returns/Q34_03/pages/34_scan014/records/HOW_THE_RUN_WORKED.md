# How the run worked: Q34_03_34_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_03_34_014

Page: cote 34, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:41 UTC.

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
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:08 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-02 11:39:30 UTC  CROP  P01 P01_c01.jpg scan_box=221,66,294,107 size=700x393
2026-12-02 11:39:30 UTC  CROP  P02 P02_c01.jpg scan_box=486,144,708,229 size=700x268
2026-12-02 11:39:31 UTC  CROP  P02 P02_c02.jpg scan_box=748,127,986,226 size=700x291
2026-12-02 11:39:31 UTC  CROP  P04 P04_c01.jpg scan_box=1321,396,1410,463 size=700x527
2026-12-02 11:39:32 UTC  CROP  P07 P07_c01.jpg scan_box=1560,809,1650,866 size=700x443
2026-12-02 11:39:32 UTC  CROP  P08 P08_c01.jpg scan_box=1361,842,1497,898 size=700x288
2026-12-02 11:39:33 UTC  CROP  P10 P10_c01.jpg scan_box=1034,953,1628,1013 size=700x71
2026-12-02 11:39:33 UTC  CROP  P11 P11_c01.jpg scan_box=220,1194,521,1309 size=700x267 on=G04
2026-12-02 11:39:34 UTC  CROP  P12 P12_c01.jpg scan_box=307,1275,978,1481 size=700x215
2026-12-02 11:39:34 UTC  CROP  X01 X01_c01.jpg scan_box=21,1316,280,1609 size=619x700 on=G04
2026-12-02 11:39:35 UTC  CROP  X02 X02_c01.jpg scan_box=57,1768,244,1863 size=700x356 on=G04
2026-12-02 11:41:17 UTC  READINGS  places=8 letters=16 seen_sha256=1f87c384a64ec88c5d852e1b41cf5535b63ab6f4e98757da3f4f029e7fe56e7a
2026-12-02 11:44:51 UTC  APPLY  places=8 changed=4 page_sha256=002444a0dbb33f4e15f41b2581cfe46f1960a3fde4ad8b897fb128c629924c64 answers_sha256=df4c26cbd3eb0e580f5cbba3a4779c9847bc0456a8aedf0883ddfdecdd1c9e48 unknown_commands=4
2026-12-02 11:44:52 UTC  DONE  all conditions hold
2026-12-02 11:46:19 UTC  APPLY  places=8 changed=4 page_sha256=67bb31ee7f949d0fc34ea25088a0686640a7b4a304ea10b3a4cea284bcd0d226 answers_sha256=c6867b6c95c31e04d95866d84dcc053b13248fedc33f595ae3eba4e5530f1bec unknown_commands=0
2026-12-02 11:46:20 UTC  DONE  all conditions hold
2026-12-02 12:13:41 UTC  DONE  all conditions hold
```
