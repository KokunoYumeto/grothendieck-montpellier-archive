# How the run worked: Q21_03_21_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_03_21_019

Page: cote 21, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 08:51:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:28:11 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=29
2026-12-03 08:30:09 UTC  CROP  P01 P01_c01.jpg scan_box=734,137,831,220 size=700x599
2026-12-03 08:30:09 UTC  CROP  P01 P01_c02.jpg scan_box=1026,250,1280,420 size=700x469
2026-12-03 08:30:09 UTC  CROP  P03 P03_c01.jpg scan_box=1085,422,1226,522 size=700x496
2026-12-03 08:30:09 UTC  CROP  P05 P05_c01.jpg scan_box=958,586,1087,650 size=700x347
2026-12-03 08:30:09 UTC  CROP  P06 P06_c01.jpg scan_box=811,686,895,768 size=700x683
2026-12-03 08:30:10 UTC  CROP  P07 P07_c01.jpg scan_box=316,807,453,890 size=700x424
2026-12-03 08:30:10 UTC  CROP  P08 P08_c01.jpg scan_box=915,782,998,871 size=653x700
2026-12-03 08:30:10 UTC  CROP  P10 P10_c01.jpg scan_box=358,1051,1010,1158 size=700x115
2026-12-03 08:30:10 UTC  CROP  P12 P12_c01.jpg scan_box=654,1257,773,1330 size=700x429
2026-12-03 08:30:10 UTC  CROP  P13 P13_c01.jpg scan_box=1242,1248,1476,1329 size=700x242
2026-12-03 08:30:11 UTC  CROP  P14 P14_c01.jpg scan_box=1479,1245,1667,1315 size=700x261
2026-12-03 08:30:11 UTC  CROP  P15 P15_c01.jpg scan_box=384,1328,691,1398 size=700x160
2026-12-03 08:30:11 UTC  CROP  P16 P16_c01.jpg scan_box=855,1336,1221,1393 size=700x109
2026-12-03 08:30:11 UTC  CROP  P17 P17_c01.jpg scan_box=935,1379,1163,1460 size=700x249
2026-12-03 08:30:11 UTC  CROP  P18 P18_c01.jpg scan_box=841,1474,1059,1555 size=700x260
2026-12-03 08:30:12 UTC  CROP  P18 P18_c02.jpg scan_box=925,1529,1165,1628 size=700x289
2026-12-03 08:30:12 UTC  CROP  P19 P19_c01.jpg scan_box=881,1718,1002,1793 size=700x434
2026-12-03 08:30:12 UTC  CROP  P20 P20_c01.jpg scan_box=493,1794,1001,1874 size=700x110
2026-12-03 08:30:12 UTC  CROP  P22 P22_c01.jpg scan_box=394,1896,542,1958 size=700x293
2026-12-03 08:30:12 UTC  CROP  P23 P23_c01.jpg scan_box=1252,1873,1311,1930 size=700x676
2026-12-03 08:30:12 UTC  CROP  P25 P25_c01.jpg scan_box=388,1959,808,2047 size=700x147
2026-12-03 08:30:13 UTC  CROP  P30 P30_c01.jpg scan_box=22,2051,157,2154 size=700x534 on=page.jpg
2026-12-03 08:31:46 UTC  READINGS  places=24 letters=48 seen_sha256=d12a2b13508f27825327110f884aedb47d7937d7ea290503f7eabd7c673ff974
2026-12-03 08:32:58 UTC  CROP  P13 P13_c02.jpg scan_box=1378,1274,1425,1321 size=700x700
2026-12-03 08:32:58 UTC  CROP  P30 P30_c02.jpg scan_box=1345,1101,1642,1177 size=700x179 on=G03
2026-12-03 08:34:34 UTC  APPLY  places=24 changed=8 page_sha256=fb44ee780ebc0559d7bfbe0450024ad719584f1543298fb70bd4cb9575cb21c3 answers_sha256=946f2d4c85629a20514db53d430c297f4ed623cc00594e6f9faa8d76f1bf8cf0 unknown_commands=0
2026-12-03 08:34:34 UTC  DONE  all conditions hold
2026-12-03 08:51:35 UTC  APPLY  places=24 changed=8 page_sha256=fb44ee780ebc0559d7bfbe0450024ad719584f1543298fb70bd4cb9575cb21c3 answers_sha256=eeba37a871e13cd03380ed0dab690147e4f5c665c355db1c13362b8d43a68387 unknown_commands=0
2026-12-03 08:51:35 UTC  DONE  all conditions hold
```
