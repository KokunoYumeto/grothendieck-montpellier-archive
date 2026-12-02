# How the run worked: Q161x4_02_161-4_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_02_161-4_008

Page: cote 161-4, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:57 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=24
2026-12-02 08:18:37 UTC  CROP  P02 P02_c01.jpg scan_box=786,194,920,247 size=700x277
2026-12-02 08:18:37 UTC  CROP  P04 P04_c01.jpg scan_box=988,404,1106,445 size=700x243
2026-12-02 08:18:37 UTC  CROP  P05 P05_c01.jpg scan_box=240,527,307,592 size=700x679
2026-12-02 08:18:37 UTC  CROP  P06 P06_c01.jpg scan_box=353,597,448,701 size=639x700
2026-12-02 08:18:37 UTC  CROP  P06 P06_c02.jpg scan_box=567,611,700,694 size=700x437
2026-12-02 08:18:37 UTC  CROP  P08 P08_c01.jpg scan_box=1121,732,1303,794 size=700x238
2026-12-02 08:18:38 UTC  CROP  P09 P09_c01.jpg scan_box=509,794,619,861 size=700x426
2026-12-02 08:18:38 UTC  CROP  P13 P13_c01.jpg scan_box=527,935,688,995 size=700x261
2026-12-02 08:18:38 UTC  CROP  P15 P15_c01.jpg scan_box=574,1007,691,1070 size=700x377
2026-12-02 08:18:38 UTC  CROP  P16 P16_c01.jpg scan_box=1550,1097,1706,1174 size=700x346
2026-12-02 08:18:38 UTC  CROP  P19 P19_c01.jpg scan_box=514,1294,591,1362 size=700x618
2026-12-02 08:18:38 UTC  CROP  P19 P19_c02.jpg scan_box=594,1299,726,1354 size=700x292
2026-12-02 08:18:39 UTC  CROP  P20 P20_c01.jpg scan_box=512,1410,563,1456 size=700x631
2026-12-02 08:18:39 UTC  CROP  P21 P21_c01.jpg scan_box=929,1404,1197,1455 size=700x133
2026-12-02 08:18:39 UTC  CROP  P23 P23_c01.jpg scan_box=1361,1648,1480,1715 size=700x394
2026-12-02 08:18:39 UTC  CROP  P24 P24_c01.jpg scan_box=1038,1771,1144,1825 size=700x357
2026-12-02 08:20:03 UTC  READINGS  places=16 letters=32 seen_sha256=a175ed84997019794f31852eea03d0116f519b12dfbe74bda2bd4d71fabd9b74
2026-12-02 08:21:46 UTC  CROP  P07 P07_c01.jpg scan_box=207,716,294,788 size=700x579
2026-12-02 08:21:46 UTC  CROP  P11 P11_c01.jpg scan_box=1130,796,1287,868 size=700x321
2026-12-02 08:23:20 UTC  APPLY  places=16 changed=6 page_sha256=642a3eb6ee842c20a5057196fdc1f3438ea70d4cba34cc52264ca9ab7f0b039a answers_sha256=6bfca137b9ed7743951d61bb4cedcacbb159ba275aff1d79c4d9a89495488604 unknown_commands=0
2026-12-02 08:23:21 UTC  DONE  all conditions hold
2026-12-02 09:15:51 UTC  DONE  all conditions hold
```
