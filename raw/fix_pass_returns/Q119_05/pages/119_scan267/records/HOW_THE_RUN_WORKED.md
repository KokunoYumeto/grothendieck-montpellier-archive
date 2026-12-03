# How the run worked: Q119_05_119_267

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_05_119_267

Page: cote 119, scan 267. Written by tools/done.py from out/progress.log, 2026-12-03 08:16:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, without a close-up | 1 |

Changed without a close-up: P08 (none (G04 x1.00)).

## The log

```
2026-12-03 08:12:08 UTC  PLACES  places=1 pictures=7 his=0 placed_by_map=14
2026-12-03 08:13:25 UTC  CROP  P04 P04_c01.jpg scan_box=1209,629,1452,679 size=700x144 on=G03
2026-12-03 08:13:25 UTC  CROP  X01 X01_c01.jpg scan_box=844,949,1017,1000 size=700x206 on=G04
2026-12-03 08:13:36 UTC  READINGS  places=1 letters=2 seen_sha256=19afe6a132807782868baad03656aca6e603f948b6d5d434fe0c6f274fc03007
2026-12-03 08:14:20 UTC  CROP  X02 X02_c01.jpg scan_box=248,1904,899,2080 size=700x189 on=page.jpg
2026-12-03 08:16:42 UTC  APPLY  places=1 changed=1 page_sha256=306ff877c0fba805d9090b81bed184e2e4180354a83dcfd02d3b29073b530644 answers_sha256=473e1269b90d650a9996052a47a469d673e250ce10f1218289c3010559b195ca unknown_commands=0
2026-12-03 08:16:42 UTC  DONE  all conditions hold
```
