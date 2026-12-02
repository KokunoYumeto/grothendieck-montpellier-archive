# How the run worked: Q117_01_117_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_01_117_020

Page: cote 117, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:23 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=12
2026-12-02 13:20:19 UTC  CROP  P01 P01_c01.jpg scan_box=747,80,1183,186 size=700x170
2026-12-02 13:20:20 UTC  CROP  P02 P02_c01.jpg scan_box=1266,537,1618,618 size=700x161
2026-12-02 13:20:20 UTC  CROP  P02 P02_c02.jpg scan_box=394,651,1082,765 size=700x116
2026-12-02 13:20:20 UTC  CROP  P03 P03_c01.jpg scan_box=310,816,437,888 size=700x397 on=G03
2026-12-02 13:20:20 UTC  CROP  P04 P04_c01.jpg scan_box=329,912,816,1035 size=700x177
2026-12-02 13:20:20 UTC  CROP  P05 P05_c01.jpg scan_box=848,865,1124,1060 size=700x495
2026-12-02 13:20:20 UTC  CROP  P05 P05_c02.jpg scan_box=1105,859,1375,1028 size=700x438
2026-12-02 13:20:21 UTC  CROP  P06 P06_c01.jpg scan_box=1422,1030,1614,1155 size=700x456
2026-12-02 13:20:21 UTC  CROP  P11 P11_c01.jpg scan_box=344,2105,547,2177 size=700x248
2026-12-02 13:20:21 UTC  CROP  P12 P12_c01.jpg scan_box=748,2141,1063,2244 size=700x229
2026-12-02 13:22:01 UTC  READINGS  places=8 letters=16 seen_sha256=dd4b614f86eab1d863d6d65b0b7417768f3a12b4e1c5c2d5ff96c1b0a7674453
2026-12-02 13:25:19 UTC  APPLY  places=8 changed=6 page_sha256=d0b4ca542974b5d7b52897d6b13dde1bd45f6fe1ca38131c91fe8c286eaa9c59 answers_sha256=33ebde4f6ae1d9c388eb090707cfa41f1c2afa6fa004d992f7014d546366001f unknown_commands=0
2026-12-02 13:25:19 UTC  DONE  all conditions hold
2026-12-02 13:28:07 UTC  DONE  all conditions hold
```
