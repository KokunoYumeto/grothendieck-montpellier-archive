# How the run worked: Q157x5_52_157-5_263

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_52_157-5_263

Page: cote 157-5, scan 263. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:37 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=25
2026-12-03 15:58:38 UTC  CROP  P08 P08_c01.jpg scan_box=1459,443,1665,538 size=700x323
2026-12-03 15:58:38 UTC  CROP  P12 P12_c01.jpg scan_box=1507,708,1665,798 size=700x399
2026-12-03 15:58:39 UTC  CROP  P13 P13_c01.jpg scan_box=1266,786,1449,874 size=700x337
2026-12-03 15:58:39 UTC  CROP  P17 P17_c01.jpg scan_box=1163,1175,1659,1302 size=700x179
2026-12-03 15:58:39 UTC  CROP  P17 P17_c02.jpg scan_box=255,1309,679,1485 size=700x291
2026-12-03 15:58:39 UTC  CROP  P18 P18_c01.jpg scan_box=215,1601,443,1703 size=700x313
2026-12-03 15:59:45 UTC  READINGS  places=5 letters=5 seen_sha256=b74466e347a3e96e0c25ac7003bb9cf7320b5e10a1d26a6c75b4c2f7347659ec
2026-12-03 16:01:02 UTC  CROP  X01 X01_c01.jpg scan_box=547,377,757,473 size=700x320 on=G02
2026-12-03 16:02:44 UTC  APPLY  places=5 changed=6 page_sha256=511873aa0072ce1cc5d13e34227fd6b6efe968b7597e64d940f19c8134393a4e answers_sha256=06c5a4acedf8273c23d566b58c684709fb9b551836db7b27420ed50ea0809128 unknown_commands=0
2026-12-03 16:02:44 UTC  DONE  all conditions hold
```
