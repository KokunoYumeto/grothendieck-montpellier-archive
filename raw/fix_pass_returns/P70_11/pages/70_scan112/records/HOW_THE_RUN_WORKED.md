# How the run worked: P70_11_70_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_11_70_112

Page: cote 70, scan 112. Written by tools/done.py from out/progress.log, 2026-12-02 08:18:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: P11 (none (G03 x0.86)), P13 (none (G03 x0.86)).

## The log

```
2026-12-01 18:39:52 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=18
2026-12-01 18:41:21 UTC  CROP  P01 P01_c01.jpg scan_box=361,68,634,150 size=700x210
2026-12-01 18:41:22 UTC  CROP  P01 P01_c02.jpg scan_box=947,69,1110,165 size=700x412
2026-12-01 18:41:23 UTC  CROP  P01 P01_c03.jpg scan_box=1192,235,1445,309 size=700x205
2026-12-01 18:41:23 UTC  CROP  P02 P02_c01.jpg scan_box=370,345,687,451 size=700x234
2026-12-01 18:41:24 UTC  CROP  P02 P02_c02.jpg scan_box=760,301,1307,391 size=700x115
2026-12-01 18:41:24 UTC  CROP  P02 P02_c03.jpg scan_box=757,373,1463,513 size=700x139
2026-12-01 18:41:24 UTC  CROP  P03 P03_c01.jpg scan_box=351,569,661,670 size=700x228
2026-12-01 18:41:25 UTC  CROP  P03 P03_c02.jpg scan_box=831,544,1355,712 size=700x224
2026-12-01 18:41:25 UTC  CROP  P05 P05_c01.jpg scan_box=631,909,833,982 size=700x253
2026-12-01 18:41:26 UTC  CROP  P07 P07_c01.jpg scan_box=1185,915,1661,1068 size=700x225
2026-12-01 18:41:26 UTC  CROP  P09 P09_c01.jpg scan_box=344,1090,613,1188 size=700x255
2026-12-01 18:41:27 UTC  CROP  P15 P15_c01.jpg scan_box=355,1627,1344,1720 size=700x66
2026-12-01 18:41:27 UTC  CROP  P19 P19_c01.jpg scan_box=10,1465,360,1918 size=541x700 on=M02
2026-12-01 18:41:27 UTC  CROP  P19 P19_c02.jpg scan_box=10,1876,426,2337 size=632x700 on=M02
2026-12-01 18:42:52 UTC  CROP  P19 P19_c03.jpg scan_box=176,1658,299,1779 size=700x689 on=M02
2026-12-01 18:43:21 UTC  READINGS  places=11 letters=20 seen_sha256=24f11b6c2b06992d19f94c901ebaf3707b375a47c32d9fd310cb59062dd0ad0d
2026-12-02 07:59:01 UTC  APPLY  places=11 changed=8 page_sha256=fbfe5bcc4030f7d0cdd124a399ac06667854823c573c65d5937750486a6c3a5d answers_sha256=615355ca9c945f3e702724efaacc81470fc8ae949be81affd4be95b7a883ea0f unknown_commands=0
2026-12-02 07:59:01 UTC  DONE  all conditions hold
2026-12-02 08:18:54 UTC  DONE  all conditions hold
```
