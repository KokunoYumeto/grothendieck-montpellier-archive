# How the run worked: Q157x2_49_157-2_243

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_49_157-2_243

Page: cote 157-2, scan 243. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:15:31 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=25
2026-12-03 15:16:36 UTC  CROP  P02 P02_c01.jpg scan_box=834,158,1024,218 size=700x221
2026-12-03 15:16:37 UTC  CROP  P03 P03_c01.jpg scan_box=1046,157,1274,216 size=700x181
2026-12-03 15:16:37 UTC  CROP  P04 P04_c01.jpg scan_box=409,239,471,322 size=523x700
2026-12-03 15:16:37 UTC  CROP  P05 P05_c01.jpg scan_box=1030,207,1166,270 size=700x324
2026-12-03 15:16:37 UTC  CROP  P09 P09_c01.jpg scan_box=388,398,572,465 size=700x255
2026-12-03 15:16:38 UTC  CROP  P11 P11_c01.jpg scan_box=1274,323,1470,396 size=700x261
2026-12-03 15:16:38 UTC  CROP  P13 P13_c01.jpg scan_box=897,542,1089,607 size=700x237
2026-12-03 15:16:38 UTC  CROP  P13 P13_c02.jpg scan_box=917,637,1186,704 size=700x174
2026-12-03 15:16:38 UTC  CROP  P14 P14_c01.jpg scan_box=943,678,1586,776 size=700x107
2026-12-03 15:16:38 UTC  CROP  P16 P16_c01.jpg scan_box=871,1397,1167,1515 size=700x279
2026-12-03 15:16:39 UTC  CROP  P18 P18_c01.jpg scan_box=609,1844,1020,1930 size=700x146
2026-12-03 15:16:39 UTC  CROP  P19 P19_c01.jpg scan_box=1063,1852,1486,1952 size=700x165
2026-12-03 15:16:39 UTC  CROP  P23 P23_c01.jpg scan_box=899,2102,1366,2213 size=700x166
2026-12-03 15:16:39 UTC  CROP  P24 P24_c01.jpg scan_box=889,2199,1144,2292 size=700x255
2026-12-03 15:16:40 UTC  CROP  P25 P25_c01.jpg scan_box=1337,2145,1541,2248 size=700x353
2026-12-03 15:17:55 UTC  READINGS  places=14 letters=14 seen_sha256=e93b148b79ea0f583aa69a9db133fbd96204eafa673761cc33ff5a739f817a8c
2026-12-03 15:18:44 UTC  CROP  P18 P18_c02.jpg scan_box=383,1827,841,1950 size=700x188
2026-12-03 15:19:59 UTC  APPLY  places=14 changed=11 page_sha256=ccc38f908a7ed868c583d75afc45253b7ecceabb3568a7ac26a79b0deb6b0a16 answers_sha256=3cba952c8da376fdca705196f21614aa78a9a041cae398963fa4517c79be3c6a unknown_commands=0
2026-12-03 15:19:59 UTC  DONE  all conditions hold
```
