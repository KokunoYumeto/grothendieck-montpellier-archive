# How the run worked: Q157x5_59_157-5_295

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_59_157-5_295

Page: cote 157-5, scan 295. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X01 (none (G04 x0.65)).

## The log

```
2026-12-03 18:25:30 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-03 18:26:15 UTC  CROP  P01 P01_c01.jpg scan_box=686,81,1025,170 size=700x184
2026-12-03 18:26:15 UTC  CROP  P02 P02_c01.jpg scan_box=594,541,827,620 size=700x237
2026-12-03 18:26:15 UTC  CROP  P03 P03_c01.jpg scan_box=1078,523,1291,642 size=700x391
2026-12-03 18:26:15 UTC  CROP  P04 P04_c01.jpg scan_box=1067,671,1323,820 size=700x407
2026-12-03 18:26:15 UTC  CROP  P05 P05_c01.jpg scan_box=207,920,294,1067 size=414x700
2026-12-03 18:26:15 UTC  CROP  P06 P06_c01.jpg scan_box=191,1042,367,1157 size=700x457
2026-12-03 18:26:16 UTC  CROP  P08 P08_c01.jpg scan_box=1142,1277,1330,1385 size=700x402
2026-12-03 18:26:16 UTC  CROP  P10 P10_c01.jpg scan_box=653,1474,730,1570 size=561x700
2026-12-03 18:26:16 UTC  CROP  P13 P13_c01.jpg scan_box=1506,1728,1634,1812 size=700x459
2026-12-03 18:26:16 UTC  CROP  P16 P16_c01.jpg scan_box=770,2058,1260,2193 size=700x193
2026-12-03 18:26:16 UTC  CROP  P20 P20_c01.jpg scan_box=13,1540,261,1988 size=388x700 on=G04
2026-12-03 18:26:53 UTC  CROP  P08 P08_c02.jpg scan_box=1131,1353,1330,1462 size=700x383
2026-12-03 18:27:31 UTC  READINGS  places=11 letters=11 seen_sha256=3c172b70b6d0cda51c79663a591b47d38eb1382c26ed11ad1270dc3ad630e453
2026-12-03 18:28:42 UTC  CROP  P16 P16_c02.jpg scan_box=1293,2043,1625,2152 size=700x230
2026-12-03 18:30:16 UTC  APPLY  places=11 changed=12 page_sha256=2d5df21adee61d36f44c4259c1c6a98b1435f5056ad482f7f01a4d7b482f4d12 answers_sha256=3766ede9879121c496401c24d2aca0697fc49e0a137d3ec186d7a8e40861a84f unknown_commands=0
2026-12-03 18:30:16 UTC  DONE  all conditions hold
2026-12-03 18:44:12 UTC  APPLY  places=11 changed=11 page_sha256=79cfe4b90be82c48f7693453eda713e7042fff7f1c0183370ef6cc4751253d53 answers_sha256=f1b75354493c36a0e696ef705c692ba5482f6fa3f76164ada57e6f7d625a03e5 unknown_commands=0
2026-12-03 18:44:12 UTC  DONE  all conditions hold
2026-12-03 18:49:18 UTC  DONE  all conditions hold
```
