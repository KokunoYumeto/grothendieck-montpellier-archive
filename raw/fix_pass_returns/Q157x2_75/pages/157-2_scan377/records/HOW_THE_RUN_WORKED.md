# How the run worked: Q157x2_75_157-2_377

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_75_157-2_377

Page: cote 157-2, scan 377. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:47 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-03 16:07:17 UTC  CROP  P01 P01_c01.jpg scan_box=557,117,1034,213 size=700x141
2026-12-03 16:07:17 UTC  CROP  P02 P02_c01.jpg scan_box=1119,514,1257,599 size=700x431
2026-12-03 16:07:17 UTC  CROP  P03 P03_c01.jpg scan_box=260,792,443,899 size=700x409
2026-12-03 16:07:17 UTC  CROP  P04 P04_c01.jpg scan_box=1107,800,1324,942 size=700x458
2026-12-03 16:07:17 UTC  CROP  P10 P10_c01.jpg scan_box=1147,1201,1232,1275 size=700x609
2026-12-03 16:07:18 UTC  CROP  P11 P11_c01.jpg scan_box=1344,1188,1552,1278 size=700x303
2026-12-03 16:07:18 UTC  CROP  P12 P12_c01.jpg scan_box=290,1327,523,1452 size=700x376
2026-12-03 16:07:18 UTC  CROP  P13 P13_c01.jpg scan_box=520,1391,802,1499 size=700x268
2026-12-03 16:07:18 UTC  CROP  P13 P13_c02.jpg scan_box=1426,1358,1635,1445 size=700x291
2026-12-03 16:07:19 UTC  CROP  P14 P14_c01.jpg scan_box=296,1534,735,1650 size=700x185 on=G04
2026-12-03 16:07:19 UTC  CROP  P16 P16_c01.jpg scan_box=605,1967,878,2074 size=700x274
2026-12-03 16:07:19 UTC  CROP  P16 P16_c02.jpg scan_box=1141,1955,1603,2140 size=700x280
2026-12-03 16:07:19 UTC  CROP  P17 P17_c01.jpg scan_box=688,2211,832,2297 size=700x418
2026-12-03 16:07:20 UTC  CROP  P19 P19_c01.jpg scan_box=195,824,519,1195 size=611x700 on=page.jpg
2026-12-03 16:07:20 UTC  CROP  P19 P19_c02.jpg scan_box=11,1123,395,1705 size=462x700 on=page.jpg
2026-12-03 16:07:20 UTC  CROP  X01 X01_c01.jpg scan_box=577,2278,864,2353 size=700x183 on=G05
2026-12-03 16:07:20 UTC  CROP  X01 X01_c02.jpg scan_box=1104,2281,1363,2344 size=700x170 on=G05
2026-12-03 16:10:10 UTC  READINGS  places=12 letters=12 seen_sha256=342cc163bab9ca934847cc7114465b056bb5771bd2971e1cd9c63b731acb5c71
2026-12-03 16:17:49 UTC  APPLY  places=12 changed=10 page_sha256=f4d9f64613ffbf85db57adc4e430d442287fd05c65b21f2bef19dbbc4e9a5142 answers_sha256=be704960de6dcb72960291f57fca0a5b28f8ab2b09a6873bc516f24de2b4d4d6 unknown_commands=0
2026-12-03 16:17:49 UTC  DONE  all conditions hold
2026-12-03 16:22:10 UTC  DONE  all conditions hold
```
