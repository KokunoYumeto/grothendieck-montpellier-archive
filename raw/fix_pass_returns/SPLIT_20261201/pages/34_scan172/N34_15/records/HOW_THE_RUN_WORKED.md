# How the run worked: N34_15_34_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_15_34_172

Page: cote 34, scan 172. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:53:25 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=13
2026-12-01 17:54:05 UTC  CROP  P09 P09_c01.jpg scan_box=583,415,669,482 size=700x545
2026-12-01 17:54:05 UTC  CROP  P10 P10_c01.jpg scan_box=612,492,696,552 size=700x500
2026-12-01 17:54:05 UTC  CROP  P27 P27_c01.jpg scan_box=845,1172,996,1262 size=700x417
2026-12-01 17:54:06 UTC  CROP  P30 P30_c01.jpg scan_box=1171,1290,1304,1357 size=700x353
2026-12-01 17:54:06 UTC  CROP  P34 P34_c01.jpg scan_box=304,1781,674,1868 size=700x165
2026-12-01 17:54:06 UTC  CROP  P38 P38_c01.jpg scan_box=703,1823,888,1895 size=700x272
2026-12-01 17:54:06 UTC  CROP  P28 P28_c01.jpg scan_box=1475,1163,1648,1253 size=700x364
2026-12-01 17:54:06 UTC  CROP  P08 P08_c01.jpg scan_box=1114,318,1327,396 size=700x256
2026-12-01 17:55:02 UTC  READINGS  places=6 letters=10 seen_sha256=8b7835a99fb7bbb934c8fcd9154e89dd74633c53a720b235a63460efae5b3101
2026-12-01 17:55:43 UTC  CROP  P27 P27_c02.jpg scan_box=896,1171,943,1216 size=700x670
2026-12-01 17:57:12 UTC  APPLY  places=6 changed=5 page_sha256=a0fa14320415b7ed5c286b8e1e09b7b469ced297e2b59c4165748e9e7f51f89f answers_sha256=cf28226be1ac438062d0bb2381ae7ca3a0450ea2a3f4886c8dbfe2d66eefebd0 unknown_commands=0
2026-12-01 17:57:13 UTC  DONE  all conditions hold
2026-12-01 18:08:24 UTC  APPLY  places=6 changed=5 page_sha256=a0fa14320415b7ed5c286b8e1e09b7b469ced297e2b59c4165748e9e7f51f89f answers_sha256=1d4cbc347c0c29e333ef30aa2de22db328a0b4abc64003edd3dbf71cb2946ef7 unknown_commands=0
2026-12-01 18:09:40 UTC  DONE  all conditions hold
```
