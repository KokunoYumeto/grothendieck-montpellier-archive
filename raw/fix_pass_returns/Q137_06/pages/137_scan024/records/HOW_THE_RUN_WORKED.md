# How the run worked: Q137_06_137_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_06_137_024

Page: cote 137, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 14:25:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:22:14 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=11
2026-12-03 14:22:37 UTC  CROP  P01 P01_c01.jpg scan_box=460,114,871,218 size=700x177
2026-12-03 14:22:37 UTC  CROP  P01 P01_c02.jpg scan_box=952,110,1369,210 size=700x168
2026-12-03 14:22:37 UTC  CROP  P05 P05_c01.jpg scan_box=1144,602,1476,731 size=700x272
2026-12-03 14:22:38 UTC  CROP  P06 P06_c01.jpg scan_box=525,979,908,1104 size=700x228
2026-12-03 14:22:38 UTC  CROP  P09 P09_c01.jpg scan_box=507,1324,1104,1425 size=700x118
2026-12-03 14:22:38 UTC  CROP  P10 P10_c01.jpg scan_box=836,1436,1360,1518 size=700x110
2026-12-03 14:23:19 UTC  CROP  P05 P05_c02.jpg scan_box=1155,613,1305,721 size=700x504
2026-12-03 14:23:19 UTC  CROP  P10 P10_c02.jpg scan_box=36,997,460,1159 size=700x267 on=page.jpg
2026-12-03 14:23:19 UTC  CROP  X01 X01_c01.jpg scan_box=1152,190,1318,287 size=700x409 on=G01
2026-12-03 14:23:20 UTC  CROP  X02 X02_c01.jpg scan_box=506,1124,753,1236 size=700x317 on=G02
2026-12-03 14:23:45 UTC  READINGS  places=5 letters=10 seen_sha256=df81ec09a10cd67ad276722d34d8c83692962f21b7aabb28c565bdbfc01c9153
2026-12-03 14:25:51 UTC  APPLY  places=5 changed=6 page_sha256=a94c060510c7a196771152fe3eef1653b4967328b1ff1817418dc4eeea6d6184 answers_sha256=305333e76e2eab9eefb865c95db29ffd71090b7ee4da1bf0162dd65315fd1b4a unknown_commands=0
2026-12-03 14:25:51 UTC  DONE  all conditions hold
```
