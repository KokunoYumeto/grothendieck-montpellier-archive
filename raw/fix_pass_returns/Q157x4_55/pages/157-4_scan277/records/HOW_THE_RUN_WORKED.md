# How the run worked: Q157x4_55_157-4_277

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_55_157-4_277

Page: cote 157-4, scan 277. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:42 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=19
2026-12-03 15:53:02 UTC  CROP  P01 P01_c01.jpg scan_box=250,66,630,186 size=700x221
2026-12-03 15:53:02 UTC  CROP  P02 P02_c01.jpg scan_box=1041,83,1379,157 size=700x153
2026-12-03 15:53:02 UTC  CROP  P03 P03_c01.jpg scan_box=904,170,1105,270 size=700x348
2026-12-03 15:53:03 UTC  CROP  P05 P05_c01.jpg scan_box=283,406,365,492 size=667x700
2026-12-03 15:53:03 UTC  CROP  P06 P06_c01.jpg scan_box=291,815,645,972 size=700x310
2026-12-03 15:53:03 UTC  CROP  P06 P06_c02.jpg scan_box=986,757,1374,892 size=700x244
2026-12-03 15:53:03 UTC  CROP  P10 P10_c01.jpg scan_box=301,1541,663,1706 size=700x319
2026-12-03 15:53:04 UTC  CROP  P14 P14_c01.jpg scan_box=1041,1811,1461,1914 size=700x172
2026-12-03 15:53:04 UTC  CROP  P18 P18_c01.jpg scan_box=954,2069,1158,2170 size=700x347
2026-12-03 15:54:45 UTC  CROP  P18 P18_c02.jpg scan_box=880,2080,1020,2172 size=700x460
2026-12-03 15:55:12 UTC  READINGS  places=8 letters=8 seen_sha256=04d38f0d7684643d449585d60140b595df3741f5377fb2d52ce59b73ec121052
2026-12-03 15:57:22 UTC  CROP  X01 X01_c01.jpg scan_box=636,1686,820,1771 size=700x323 on=G03
2026-12-03 15:58:35 UTC  APPLY  places=8 changed=7 page_sha256=142c60ac203d5d307a4090a6fb8659bce53997b50b4a0be6fd2699fc9b16e944 answers_sha256=6874d56e43c58fb93b46de41a27afb75ca331d995e93b5fa5b2a38a83829ccc0 unknown_commands=0
2026-12-03 15:58:35 UTC  DONE  all conditions hold
```
