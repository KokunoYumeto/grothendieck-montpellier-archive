# How the run worked: Q157x4_60_157-4_303

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_60_157-4_303

Page: cote 157-4, scan 303. Written by tools/done.py from out/progress.log, 2026-12-03 17:33:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:21:01 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=16
2026-12-03 17:22:30 UTC  CROP  P01 P01_c01.jpg scan_box=703,81,961,157 size=700x206
2026-12-03 17:22:30 UTC  CROP  P02 P02_c01.jpg scan_box=948,151,1421,243 size=700x136
2026-12-03 17:22:31 UTC  CROP  P03 P03_c01.jpg scan_box=1445,136,1641,206 size=700x250
2026-12-03 17:22:31 UTC  CROP  P04 P04_c01.jpg scan_box=282,272,495,346 size=700x243
2026-12-03 17:22:31 UTC  CROP  P05 P05_c01.jpg scan_box=1537,195,1654,285 size=700x538
2026-12-03 17:22:31 UTC  CROP  P06 P06_c01.jpg scan_box=615,262,881,359 size=700x255
2026-12-03 17:22:31 UTC  CROP  P06 P06_c02.jpg scan_box=954,258,1375,344 size=700x143
2026-12-03 17:22:32 UTC  CROP  P09 P09_c01.jpg scan_box=1499,844,1630,946 size=700x545
2026-12-03 17:22:32 UTC  CROP  P10 P10_c01.jpg scan_box=239,1179,417,1338 size=700x625
2026-12-03 17:22:32 UTC  CROP  P10 P10_c02.jpg scan_box=1246,1161,1671,1291 size=700x214
2026-12-03 17:22:32 UTC  CROP  P11 P11_c01.jpg scan_box=779,1317,1026,1461 size=700x408
2026-12-03 17:22:32 UTC  CROP  P12 P12_c01.jpg scan_box=289,1572,823,1707 size=700x177 on=G03
2026-12-03 17:22:33 UTC  CROP  P12 P12_c02.jpg scan_box=1237,1555,1448,1650 size=700x315 on=G03
2026-12-03 17:22:33 UTC  CROP  P14 P14_c01.jpg scan_box=820,1798,1053,1880 size=700x246 on=G03
2026-12-03 17:22:33 UTC  CROP  P16 P16_c01.jpg scan_box=333,2210,695,2318 size=700x209
2026-12-03 17:24:51 UTC  READINGS  places=12 letters=12 seen_sha256=62676faa1bd3438a97c4a79900ef516c7c5e90ad3ff5b2ff79d4ce7dda85e032
2026-12-03 17:27:23 UTC  CROP  X01 X01_c01.jpg scan_box=1125,378,1356,466 size=700x267 on=G01
2026-12-03 17:27:24 UTC  CROP  X02 X02_c01.jpg scan_box=1147,69,1346,151 size=700x288 on=G01
2026-12-03 17:27:24 UTC  CROP  X03 X03_c01.jpg scan_box=451,443,632,525 size=700x317 on=G01
2026-12-03 17:27:24 UTC  CROP  X04 X04_c01.jpg scan_box=1459,369,1624,447 size=700x331 on=G01
2026-12-03 17:27:24 UTC  CROP  X05 X05_c01.jpg scan_box=1265,944,1535,1044 size=700x259 on=G02
2026-12-03 17:32:52 UTC  APPLY  places=12 changed=14 page_sha256=53723846b60e8df7eacecc4d877c4f6c237023ba8eae04e3ed1716c604a10a6c answers_sha256=be89dd09c8e73e8a35c594c9a0cf8e4c984d232ba1f524ddc97425b772323b50 unknown_commands=0
2026-12-03 17:32:53 UTC  DONE  all conditions hold
2026-12-03 17:33:34 UTC  DONE  all conditions hold
```
