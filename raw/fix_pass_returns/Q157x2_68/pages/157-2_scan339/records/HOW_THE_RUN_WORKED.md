# How the run worked: Q157x2_68_157-2_339

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_68_157-2_339

Page: cote 157-2, scan 339. Written by tools/done.py from out/progress.log, 2026-12-03 18:21:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:22 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=16
2026-12-03 18:16:07 UTC  CROP  P01 P01_c01.jpg scan_box=751,93,1022,174 size=700x209
2026-12-03 18:16:08 UTC  CROP  P02 P02_c01.jpg scan_box=1090,84,1445,162 size=700x154
2026-12-03 18:16:08 UTC  CROP  P07 P07_c01.jpg scan_box=1090,492,1206,557 size=700x392
2026-12-03 18:16:08 UTC  CROP  P10 P10_c01.jpg scan_box=599,1346,890,1497 size=700x363
2026-12-03 18:16:08 UTC  CROP  P10 P10_c02.jpg scan_box=892,1335,1250,1480 size=700x284
2026-12-03 18:16:08 UTC  CROP  P10 P10_c03.jpg scan_box=1261,1324,1658,1475 size=700x266
2026-12-03 18:16:08 UTC  CROP  P12 P12_c01.jpg scan_box=546,1587,871,1693 size=700x228
2026-12-03 18:16:09 UTC  CROP  P12 P12_c02.jpg scan_box=1235,1565,1618,1672 size=700x196
2026-12-03 18:16:09 UTC  CROP  P13 P13_c01.jpg scan_box=236,1699,574,1807 size=700x224
2026-12-03 18:16:09 UTC  CROP  P14 P14_c01.jpg scan_box=1292,1989,1517,2093 size=700x324
2026-12-03 18:16:09 UTC  CROP  P16 P16_c01.jpg scan_box=234,2204,776,2322 size=700x152
2026-12-03 18:16:09 UTC  CROP  P16 P16_c02.jpg scan_box=1182,2183,1591,2308 size=700x214
2026-12-03 18:16:10 UTC  CROP  P17 P17_c01.jpg scan_box=15,1564,555,2302 size=512x700 on=page.jpg
2026-12-03 18:16:57 UTC  CROP  P16 P16_c03.jpg scan_box=771,2211,1185,2342 size=700x221
2026-12-03 18:18:12 UTC  READINGS  places=9 letters=9 seen_sha256=830d415f7fe5351d910cc0d0b74bb116c3fd08c24ba4bbed87d0bbbb34417aff
2026-12-03 18:21:01 UTC  APPLY  places=9 changed=8 page_sha256=54564357f400c5e0ed09813da7769f4ede036ba0f259a258a6f4b2e9c56c506d answers_sha256=eeb895fd7eb8adb75c1c20b8bbcda5960661f6b6208f39f049101c07a314c9b6 unknown_commands=1
2026-12-03 18:21:01 UTC  DONE  all conditions hold
2026-12-03 18:21:43 UTC  APPLY  places=9 changed=8 page_sha256=580f8b4e284323f3efda6e7ec1827bbce967b004c9e6f225613032ff9d287f09 answers_sha256=f1370e41583e9c3a2dca8695d6b61a6500789d667265557b44436c8979034490 unknown_commands=0
2026-12-03 18:21:43 UTC  DONE  all conditions hold
```
