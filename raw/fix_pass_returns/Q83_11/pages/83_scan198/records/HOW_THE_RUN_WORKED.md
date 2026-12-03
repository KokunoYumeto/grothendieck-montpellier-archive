# How the run worked: Q83_11_83_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_11_83_198

Page: cote 83, scan 198. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:36 UTC  PLACES  places=4 pictures=8 his=0 placed_by_map=15
2026-12-03 15:23:07 UTC  CROP  P03 P03_c01.jpg scan_box=834,1931,1436,1991 size=700x70 on=G07
2026-12-03 15:23:08 UTC  CROP  P05 P05_c01.jpg scan_box=1173,1603,1496,1664 size=700x132 on=page.jpg
2026-12-03 15:23:08 UTC  CROP  P08 P08_c01.jpg scan_box=572,1373,634,1427 size=700x610 on=G06
2026-12-03 15:23:08 UTC  CROP  P15 P15_c01.jpg scan_box=299,306,440,364 size=700x288 on=G01
2026-12-03 15:23:37 UTC  READINGS  places=4 letters=4 seen_sha256=c080b63724cd9b3e48686458d583652011c6cea02030cc06980a3f9c5cdecd47
2026-12-03 15:24:22 UTC  CROP  X01 X01_c01.jpg scan_box=830,1504,1018,1553 size=700x182 on=G06
2026-12-03 15:24:22 UTC  CROP  X02 X02_c01.jpg scan_box=839,475,974,516 size=700x213 on=G01
2026-12-03 15:25:21 UTC  APPLY  places=4 changed=4 page_sha256=0c54e3020aa1e3e754d7887b65fb4d32fdc134f16181c63d991e922ac3eca445 answers_sha256=ec2c2919e2a2f5f86a793ec7fe218539cbfe3e271bd26102a8c1914930e0150b unknown_commands=0
2026-12-03 15:25:21 UTC  DONE  all conditions hold
```
