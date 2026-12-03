# How the run worked: Q157x5_19_157-5_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_19_157-5_099

Page: cote 157-5, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:38 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=18
2026-12-03 15:56:43 UTC  CROP  P04 P04_c01.jpg scan_box=1456,818,1573,906 size=700x526
2026-12-03 15:56:43 UTC  CROP  P06 P06_c01.jpg scan_box=513,1074,761,1173 size=700x279
2026-12-03 15:56:43 UTC  CROP  P08 P08_c01.jpg scan_box=239,1280,541,1403 size=700x285
2026-12-03 15:56:44 UTC  CROP  P09 P09_c01.jpg scan_box=1004,1274,1207,1385 size=700x383 on=G03
2026-12-03 15:56:44 UTC  CROP  P11 P11_c01.jpg scan_box=259,1883,360,1954 size=700x492
2026-12-03 15:56:44 UTC  CROP  P12 P12_c01.jpg scan_box=1382,1718,1566,1799 size=700x308
2026-12-03 15:56:44 UTC  CROP  P14 P14_c01.jpg scan_box=1377,1880,1541,1980 size=700x427
2026-12-03 15:56:44 UTC  CROP  P16 P16_c01.jpg scan_box=659,2087,1305,2236 size=700x161
2026-12-03 15:56:44 UTC  CROP  X01 X01_c01.jpg scan_box=1029,267,1144,324 size=700x347 on=G01
2026-12-03 15:56:45 UTC  CROP  X02 X02_c01.jpg scan_box=566,613,1297,671 size=700x56 on=G01
2026-12-03 15:58:14 UTC  READINGS  places=8 letters=8 seen_sha256=6cfe95bdaad88336f97aad94b741a784ac971c66bd9243abbe810b5db0efb570
2026-12-03 15:59:59 UTC  CROP  X03 X03_c01.jpg scan_box=567,997,665,1072 size=700x536 on=G02
2026-12-03 15:59:59 UTC  CROP  X04 X04_c01.jpg scan_box=1471,962,1566,1040 size=700x575 on=G02
2026-12-03 16:00:00 UTC  CROP  X05 X05_c01.jpg scan_box=1291,1902,1378,1981 size=700x636 on=G03
2026-12-03 16:03:08 UTC  APPLY  places=8 changed=13 page_sha256=3ee36a995d25f1c8365e5769acb7b0bf149bb545eb3e537f5b453910c3d6e41b answers_sha256=ecd17b957e74b56284e1b266cacec1240d6f35f5dd86d5187e1e94c65e6808db unknown_commands=0
2026-12-03 16:03:08 UTC  DONE  all conditions hold
```
