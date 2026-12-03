# How the run worked: Q157x2_07_157-2_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_07_157-2_037

Page: cote 157-2, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X03 (none (G02 x1.00)).

## The log

```
2026-12-03 15:51:52 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=13
2026-12-03 15:53:04 UTC  CROP  P01 P01_c01.jpg scan_box=615,45,939,144 size=700x214
2026-12-03 15:53:05 UTC  CROP  P01 P01_c02.jpg scan_box=965,106,1501,172 size=700x86
2026-12-03 15:53:06 UTC  CROP  P01 P01_c03.jpg scan_box=646,231,879,314 size=700x249
2026-12-03 15:53:07 UTC  CROP  P03 P03_c01.jpg scan_box=796,439,1022,510 size=700x220
2026-12-03 15:53:08 UTC  CROP  P05 P05_c01.jpg scan_box=534,885,1081,1001 size=700x148
2026-12-03 15:53:09 UTC  CROP  P05 P05_c02.jpg scan_box=1166,863,1624,992 size=700x197
2026-12-03 15:53:10 UTC  CROP  P06 P06_c01.jpg scan_box=229,1064,399,1138 size=700x305
2026-12-03 15:53:11 UTC  CROP  P08 P08_c01.jpg scan_box=228,1170,425,1273 size=700x366
2026-12-03 15:53:12 UTC  CROP  P11 P11_c01.jpg scan_box=844,1442,1420,1573 size=700x159
2026-12-03 15:53:13 UTC  CROP  P12 P12_c01.jpg scan_box=478,1916,776,2026 size=700x258
2026-12-03 15:53:14 UTC  CROP  P13 P13_c01.jpg scan_box=1183,2131,1305,2200 size=700x396
2026-12-03 15:54:48 UTC  READINGS  places=8 letters=8 seen_sha256=1cb830d4380d381bb5c9b03eb8c7e1ad901f05102c826a3294b171738253d29d
2026-12-03 15:56:20 UTC  CROP  X01 X01_c01.jpg scan_box=734,590,1034,702 size=700x261 on=page.jpg
2026-12-03 15:56:21 UTC  CROP  X02 X02_c01.jpg scan_box=370,1953,460,1998 size=700x350 on=G05
2026-12-03 15:58:35 UTC  APPLY  places=8 changed=10 page_sha256=8792a5c2155e15ec7bb19b99980fa799d7e22c42b2f513109a0bbe949d3af979 answers_sha256=8647171041c01b8291025a2fbe590421b7b0f7167025011718171db7d478b2fa unknown_commands=0
2026-12-03 15:58:35 UTC  DONE  all conditions hold
2026-12-03 16:00:16 UTC  DONE  all conditions hold
```
