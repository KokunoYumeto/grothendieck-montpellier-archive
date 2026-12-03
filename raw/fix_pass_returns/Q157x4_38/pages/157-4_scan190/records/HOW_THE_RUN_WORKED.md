# How the run worked: Q157x4_38_157-4_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_38_157-4_190

Page: cote 157-4, scan 190. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:09 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=29
2026-12-03 16:07:04 UTC  CROP  P01 P01_c01.jpg scan_box=1000,69,1122,162 size=700x534
2026-12-03 16:07:04 UTC  CROP  P02 P02_c01.jpg scan_box=225,207,334,276 size=700x443
2026-12-03 16:07:05 UTC  CROP  P03 P03_c01.jpg scan_box=800,176,1132,241 size=700x137
2026-12-03 16:07:05 UTC  CROP  P05 P05_c01.jpg scan_box=1337,232,1573,313 size=700x240
2026-12-03 16:07:05 UTC  CROP  P08 P08_c01.jpg scan_box=412,576,719,665 size=700x203
2026-12-03 16:07:05 UTC  CROP  P11 P11_c01.jpg scan_box=1427,668,1522,759 size=700x671
2026-12-03 16:07:06 UTC  CROP  P13 P13_c01.jpg scan_box=869,908,1117,1022 size=700x322
2026-12-03 16:07:06 UTC  CROP  P17 P17_c01.jpg scan_box=935,1336,1223,1464 size=700x311
2026-12-03 16:07:06 UTC  CROP  P20 P20_c01.jpg scan_box=315,1727,636,1843 size=700x253
2026-12-03 16:07:06 UTC  CROP  P22 P22_c01.jpg scan_box=700,1990,915,2074 size=700x273 on=G03
2026-12-03 16:07:06 UTC  CROP  P23 P23_c01.jpg scan_box=1392,1883,1568,1960 size=700x306
2026-12-03 16:07:07 UTC  CROP  P24 P24_c01.jpg scan_box=462,2090,949,2217 size=700x183
2026-12-03 16:07:07 UTC  CROP  P25 P25_c01.jpg scan_box=1431,1986,1659,2090 size=700x319
2026-12-03 16:07:07 UTC  CROP  P28 P28_c01.jpg scan_box=1164,2161,1334,2268 size=700x441
2026-12-03 16:08:17 UTC  READINGS  places=14 letters=14 seen_sha256=2653a8fa663dcfef0403f4214d6f1a6a5a31533a87e4fc1eb3b9d6e0b5036568
2026-12-03 16:09:29 UTC  CROP  P13 P13_c02.jpg scan_box=1184,981,1298,1068 size=700x534
2026-12-03 16:09:29 UTC  CROP  P28 P28_c02.jpg scan_box=1302,2159,1464,2270 size=700x480
2026-12-03 16:10:44 UTC  APPLY  places=14 changed=9 page_sha256=9a8199d0a6093d47129fe4d8dacea25125b3e07ba095ff88bd2a4759c7d43cce answers_sha256=1c7914a68af5fc11452f0dbe4fb5b1cd0aabd8ed6a15f2092899e7d1d24d340a unknown_commands=0
2026-12-03 16:10:44 UTC  DONE  all conditions hold
2026-12-03 16:28:13 UTC  DONE  all conditions hold
```
