# How the run worked: Q154_04_154_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_04_154_064

Page: cote 154, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: P01 (none (G01 x0.71)).

## The log

```
2026-12-02 09:15:38 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=30
2026-12-02 09:17:12 UTC  CROP  P02 P02_c01.jpg scan_box=277,200,452,304 size=700x416
2026-12-02 09:17:12 UTC  CROP  P03 P03_c01.jpg scan_box=935,207,1190,296 size=700x244
2026-12-02 09:17:13 UTC  CROP  P04 P04_c01.jpg scan_box=501,314,662,400 size=700x374
2026-12-02 09:17:13 UTC  CROP  P06 P06_c01.jpg scan_box=169,476,506,586 size=700x228 on=G02
2026-12-02 09:17:13 UTC  CROP  P08 P08_c01.jpg scan_box=270,574,783,694 size=700x164 on=G02
2026-12-02 09:17:13 UTC  CROP  P09 P09_c01.jpg scan_box=1034,645,1587,749 size=700x132 on=G02
2026-12-02 09:17:13 UTC  CROP  P11 P11_c01.jpg scan_box=488,874,829,998 size=700x255
2026-12-02 09:17:13 UTC  CROP  P11 P11_c02.jpg scan_box=821,860,1260,994 size=700x214
2026-12-02 09:17:14 UTC  CROP  P11 P11_c03.jpg scan_box=1263,852,1601,970 size=700x244
2026-12-02 09:17:14 UTC  CROP  P12 P12_c01.jpg scan_box=827,1022,1438,1128 size=700x121
2026-12-02 09:17:14 UTC  CROP  P14 P14_c01.jpg scan_box=1154,1136,1560,1252 size=700x200
2026-12-02 09:17:14 UTC  CROP  P15 P15_c01.jpg scan_box=187,1241,618,1350 size=700x177
2026-12-02 09:17:14 UTC  CROP  P19 P19_c01.jpg scan_box=2451,527,2848,649 size=700x215
2026-12-02 09:17:15 UTC  CROP  P21 P21_c01.jpg scan_box=1895,689,2730,814 size=700x105
2026-12-02 09:17:15 UTC  CROP  P23 P23_c01.jpg scan_box=1835,1176,2273,1291 size=700x184
2026-12-02 09:17:15 UTC  CROP  P24 P24_c01.jpg scan_box=2093,1263,2266,1343 size=700x324
2026-12-02 09:17:15 UTC  CROP  P26 P26_c01.jpg scan_box=2449,1263,2869,1349 size=700x143
2026-12-02 09:17:15 UTC  CROP  P28 P28_c01.jpg scan_box=2039,1432,2427,1612 size=700x325
2026-12-02 09:17:15 UTC  CROP  P29 P29_c01.jpg scan_box=1844,1656,2104,1781 size=700x337
2026-12-02 09:17:16 UTC  CROP  X01 X01_c01.jpg scan_box=1332,59,1424,165 size=608x700 on=G01
2026-12-02 09:17:16 UTC  CROP  X02 X02_c01.jpg scan_box=670,1512,934,1638 size=700x334 on=G03
2026-12-02 09:18:40 UTC  READINGS  places=18 letters=35 seen_sha256=8cc7309da49f36667faf40a6015a26e175ce9a21e84db1cc017d1144cb9f2dfd
2026-12-02 09:22:06 UTC  APPLY  places=18 changed=12 page_sha256=d26a906dc4411dffbc3ef857472a4d2701d7e66f699e1194a564c030dd99cc83 answers_sha256=42f1f6d0a3fe6892381773381329d93d1e740fff1947611f2d5fa053235cdd81 unknown_commands=0
2026-12-02 09:22:06 UTC  DONE  all conditions hold
2026-12-02 09:34:10 UTC  DONE  all conditions hold
```
