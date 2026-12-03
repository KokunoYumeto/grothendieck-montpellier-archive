# How the run worked: Q29_15_29_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_15_29_087

Page: cote 29, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:39:37 UTC  PLACES  places=1 pictures=1 his=1 placed_by_map=1
2026-12-03 14:40:37 UTC  CROP  P01 P01_c01.jpg scan_box=138,1486,613,1865 size=700x559
2026-12-03 14:40:37 UTC  CROP  P01 P01_c02.jpg scan_box=594,1533,1008,1830 size=700x502
2026-12-03 14:40:37 UTC  CROP  P01 P01_c03.jpg scan_box=545,378,831,535 size=700x384
2026-12-03 14:42:07 UTC  READINGS  places=1 letters=2 seen_sha256=fdfdd1122563e3feafaa5f9285a9430b2399e25f21ff05172a59367640b894a2
2026-12-03 14:44:47 UTC  APPLY  places=1 changed=1 page_sha256=a7f8f1778e99a35f4bb9a8a17349b7132d473460dd0371788486839dc0de5eff answers_sha256=4b8de7c88083a33d9e7f86f1dc47879a2c95c6f856a5684d7ea384ba48a90543 unknown_commands=0
2026-12-03 14:44:47 UTC  DONE  all conditions hold
2026-12-03 15:22:12 UTC  APPLY  places=1 changed=1 page_sha256=7b942110717d38f6d07bead6056e54c751082a2180ada0d7d4a05808744a0b4d answers_sha256=e10cd1eeb34bb7532bfedcf66ca013198548edefe978d0f52c8f91d6bda05883 unknown_commands=0
2026-12-03 15:22:12 UTC  DONE  all conditions hold
2026-12-03 15:24:55 UTC  DONE  all conditions hold
```
