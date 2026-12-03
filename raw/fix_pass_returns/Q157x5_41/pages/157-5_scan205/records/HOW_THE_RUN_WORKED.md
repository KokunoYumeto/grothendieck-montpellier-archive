# How the run worked: Q157x5_41_157-5_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_41_157-5_205

Page: cote 157-5, scan 205. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:17 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=27
2026-12-03 15:25:38 UTC  CROP  P03 P03_c01.jpg scan_box=169,233,588,309 size=700x127
2026-12-03 15:25:38 UTC  CROP  P05 P05_c01.jpg scan_box=166,361,333,446 size=700x356
2026-12-03 15:25:39 UTC  CROP  P08 P08_c01.jpg scan_box=1190,308,1299,391 size=700x533
2026-12-03 15:25:39 UTC  CROP  P15 P15_c01.jpg scan_box=206,888,415,966 size=700x261
2026-12-03 15:25:39 UTC  CROP  P16 P16_c01.jpg scan_box=1284,799,1365,890 size=623x700
2026-12-03 15:25:40 UTC  CROP  P21 P21_c01.jpg scan_box=255,1728,535,1804 size=700x190
2026-12-03 15:25:40 UTC  CROP  P23 P23_c01.jpg scan_box=624,1908,820,1999 size=700x325
2026-12-03 15:25:40 UTC  CROP  P25 P25_c01.jpg scan_box=1024,2193,1306,2259 size=700x164
2026-12-03 15:25:40 UTC  CROP  P27 P27_c01.jpg scan_box=477,2298,1254,2343 size=700x41
2026-12-03 15:25:41 UTC  CROP  P28 P28_c01.jpg scan_box=0,183,395,639 size=606x700
2026-12-03 15:25:41 UTC  CROP  P28 P28_c02.jpg scan_box=0,579,339,1079 size=475x700
2026-12-03 15:27:39 UTC  READINGS  places=10 letters=10 seen_sha256=73b71a9d02e8074a8c38314a3a7d841a6d8a44d593ea90f6588a6d7be2939175
2026-12-03 15:29:32 UTC  CROP  P28 P28_c03.jpg scan_box=71,307,367,683 size=551x700
2026-12-03 15:31:49 UTC  APPLY  places=10 changed=9 page_sha256=0dd22d0f7ac2f87b31a3e7c78283d07b1815a73eb9b19fe025839cfdb13c8cfe answers_sha256=7b387a2b95c0360fecd9d5a45996c222fa2eb70cb2ac0f5f3b7447236805617e unknown_commands=0
2026-12-03 15:31:49 UTC  DONE  all conditions hold
```
