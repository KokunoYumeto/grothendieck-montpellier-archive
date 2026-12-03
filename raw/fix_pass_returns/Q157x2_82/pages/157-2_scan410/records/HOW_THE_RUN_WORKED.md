# How the run worked: Q157x2_82_157-2_410

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_82_157-2_410

Page: cote 157-2, scan 410. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X03 (none (G02 x0.75)).

## The log

```
2026-12-03 16:02:43 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=25
2026-12-03 16:03:57 UTC  CROP  P02 P02_c01.jpg scan_box=806,207,1043,295 size=700x260
2026-12-03 16:03:57 UTC  CROP  P05 P05_c01.jpg scan_box=1090,679,1296,788 size=700x370
2026-12-03 16:03:57 UTC  CROP  P06 P06_c01.jpg scan_box=474,870,738,960 size=700x239
2026-12-03 16:03:57 UTC  CROP  P08 P08_c01.jpg scan_box=454,1095,772,1192 size=700x214
2026-12-03 16:03:58 UTC  CROP  P10 P10_c01.jpg scan_box=254,1321,386,1435 size=700x605
2026-12-03 16:03:58 UTC  CROP  P17 P17_c01.jpg scan_box=1037,1968,1364,2045 size=700x165
2026-12-03 16:03:58 UTC  CROP  P20 P20_c01.jpg scan_box=286,2225,372,2302 size=700x627
2026-12-03 16:03:58 UTC  CROP  P22 P22_c01.jpg scan_box=1207,2162,1300,2243 size=700x610
2026-12-03 16:03:58 UTC  CROP  P24 P24_c01.jpg scan_box=583,2255,816,2342 size=700x261
2026-12-03 16:05:17 UTC  READINGS  places=9 letters=9 seen_sha256=0e187fc6a1d88288e32af4f809719d4ce64f3a2af7939d60b9598259458851e3
2026-12-03 16:06:37 UTC  CROP  X01 X01_c01.jpg scan_box=1241,1201,1592,1288 size=700x174 on=G03
2026-12-03 16:06:37 UTC  CROP  X02 X02_c01.jpg scan_box=483,1993,628,2061 size=700x328 on=G05
2026-12-03 16:08:08 UTC  APPLY  places=9 changed=11 page_sha256=5c43d146f816911e72ba18ddbe605eea4c94936cef71b184aa25950f419c1201 answers_sha256=ccd3ff5dff26a368b7d358c2662dc096b39c2c0b5b01b593a8711170d11c3a1c unknown_commands=0
2026-12-03 16:08:08 UTC  DONE  all conditions hold
2026-12-03 16:24:51 UTC  DONE  all conditions hold
```
