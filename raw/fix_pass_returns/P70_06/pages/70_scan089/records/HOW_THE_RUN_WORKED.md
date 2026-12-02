# How the run worked: P70_06_70_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_06_70_089

Page: cote 70, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 08:06:08 UTC.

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
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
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
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:34 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=14
2026-12-01 18:43:11 UTC  CROP  P03 P03_c01.jpg scan_box=1223,224,1604,325 size=700x186
2026-12-01 18:43:13 UTC  CROP  P05 P05_c01.jpg scan_box=1488,421,1621,509 size=700x463
2026-12-01 18:43:14 UTC  CROP  P06 P06_c01.jpg scan_box=627,620,771,736 size=700x564
2026-12-01 18:43:15 UTC  CROP  P08 P08_c01.jpg scan_box=661,861,1079,1015 size=700x258
2026-12-01 18:43:15 UTC  CROP  P11 P11_c01.jpg scan_box=710,1147,848,1218 size=700x360
2026-12-01 18:43:16 UTC  CROP  P12 P12_c01.jpg scan_box=864,1345,1145,1448 size=700x257
2026-12-01 18:43:16 UTC  CROP  P13 P13_c01.jpg scan_box=1198,1331,1619,1441 size=700x183
2026-12-01 18:43:16 UTC  CROP  P14 P14_c01.jpg scan_box=551,2058,663,2131 size=700x456
2026-12-01 18:43:17 UTC  CROP  P14 P14_c02.jpg scan_box=286,1714,969,2022 size=700x316 on=page.jpg
2026-12-01 18:43:17 UTC  CROP  P14 P14_c03.jpg scan_box=956,1710,1598,2026 size=700x345 on=page.jpg
2026-12-02 07:57:47 UTC  READINGS  places=8 letters=16 seen_sha256=ad3d53426bc8593d859ef399cb791e10ac54446b8aaf5c8259a8914a11c17080
2026-12-02 08:00:27 UTC  APPLY  places=8 changed=5 page_sha256=da7d4b797dea8d77c7ae739b85381ed91772e0c01a6dc43fdfb063aaf07afd4f answers_sha256=fbeebdb2cfe22003e0d119acc043b5eab35725ff31593f60cb075588fac505d3 unknown_commands=0
2026-12-02 08:00:27 UTC  DONE  all conditions hold
2026-12-02 08:05:25 UTC  APPLY  places=8 changed=5 page_sha256=da7d4b797dea8d77c7ae739b85381ed91772e0c01a6dc43fdfb063aaf07afd4f answers_sha256=294e160e62624f7a6020eafc803b845bad490e212082eba60b286748ff1eb564 unknown_commands=0
2026-12-02 08:05:25 UTC  DONE  all conditions hold
2026-12-02 08:06:08 UTC  DONE  all conditions hold
```
