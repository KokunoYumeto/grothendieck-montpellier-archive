# How the run worked: Q157x2_46_157-2_232

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_46_157-2_232

Page: cote 157-2, scan 232. Written by tools/done.py from out/progress.log, 2026-12-03 17:21:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:15:17 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=10
2026-12-03 17:16:31 UTC  CROP  P01 P01_c01.jpg scan_box=624,18,731,88 size=700x458
2026-12-03 17:16:32 UTC  CROP  P02 P02_c01.jpg scan_box=904,15,1308,87 size=700x125
2026-12-03 17:16:32 UTC  CROP  P02 P02_c02.jpg scan_box=1129,72,1596,153 size=700x121
2026-12-03 17:16:32 UTC  CROP  P04 P04_c01.jpg scan_box=194,242,336,312 size=700x345
2026-12-03 17:16:32 UTC  CROP  P05 P05_c01.jpg scan_box=779,792,954,917 size=700x500
2026-12-03 17:16:32 UTC  CROP  P05 P05_c02.jpg scan_box=831,317,949,408 size=700x540
2026-12-03 17:16:32 UTC  CROP  P06 P06_c01.jpg scan_box=1479,1054,1657,1112 size=700x228
2026-12-03 17:16:33 UTC  CROP  P08 P08_c01.jpg scan_box=1116,1449,1274,1556 size=700x474
2026-12-03 17:16:33 UTC  CROP  P08 P08_c02.jpg scan_box=1493,1455,1642,1549 size=700x442
2026-12-03 17:16:33 UTC  CROP  P10 P10_c01.jpg scan_box=1300,2140,1659,2225 size=700x166
2026-12-03 17:18:25 UTC  READINGS  places=7 letters=7 seen_sha256=3d9097b1764c6b85b2ef2fb640ba0eb16db832cd28302dc72337ece7e891f3fd
2026-12-03 17:21:17 UTC  APPLY  places=7 changed=6 page_sha256=a7cdeb06014bd7ceb519a1b44949dabca35287d2b5ce8b8f66ca9620f3c8528d answers_sha256=15f4c39ce9882abaabc1f97d210acbf615d07e8adad9eb035eb32e32a6e511c8 unknown_commands=0
2026-12-03 17:21:17 UTC  DONE  all conditions hold
2026-12-03 17:21:51 UTC  DONE  all conditions hold
```
