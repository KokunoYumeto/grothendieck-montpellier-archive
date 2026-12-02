# How the run worked: Q39_03_39_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_03_39_019

Page: cote 39, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:33:57 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=30
2026-12-02 09:35:13 UTC  CROP  P02 P02_c01.jpg scan_box=227,201,348,264 size=700x364
2026-12-02 09:35:13 UTC  CROP  P02 P02_c02.jpg scan_box=366,195,582,295 size=700x324
2026-12-02 09:35:13 UTC  CROP  P03 P03_c01.jpg scan_box=315,303,398,366 size=700x531
2026-12-02 09:35:13 UTC  CROP  P04 P04_c01.jpg scan_box=485,291,602,352 size=700x365
2026-12-02 09:35:13 UTC  CROP  P05 P05_c01.jpg scan_box=323,368,412,433 size=700x511
2026-12-02 09:35:13 UTC  CROP  P08 P08_c01.jpg scan_box=769,558,979,643 size=700x283
2026-12-02 09:35:14 UTC  CROP  P09 P09_c01.jpg scan_box=802,644,1113,765 size=700x272
2026-12-02 09:35:14 UTC  CROP  X01 X01_c01.jpg scan_box=660,421,887,512 size=700x281 on=G02
2026-12-02 09:35:14 UTC  CROP  X02 X02_c01.jpg scan_box=260,955,457,1042 size=700x309 on=G03
2026-12-02 09:35:14 UTC  CROP  P14 P14_c01.jpg scan_box=942,918,1131,975 size=700x211
2026-12-02 09:35:14 UTC  CROP  P16 P16_c01.jpg scan_box=643,966,850,1049 size=700x281
2026-12-02 09:35:14 UTC  CROP  P19 P19_c01.jpg scan_box=195,1183,300,1262 size=700x527
2026-12-02 09:35:14 UTC  CROP  P20 P20_c01.jpg scan_box=761,1155,849,1217 size=700x493
2026-12-02 09:35:15 UTC  CROP  P22 P22_c01.jpg scan_box=705,1285,1012,1455 size=700x388
2026-12-02 09:35:15 UTC  CROP  P23 P23_c01.jpg scan_box=585,1467,710,1555 size=700x493
2026-12-02 09:35:15 UTC  CROP  P25 P25_c01.jpg scan_box=727,1571,967,1668 size=700x283
2026-12-02 09:35:15 UTC  CROP  P26 P26_c01.jpg scan_box=229,1692,482,1795 size=700x285
2026-12-02 09:35:15 UTC  CROP  P27 P27_c01.jpg scan_box=568,1669,875,1791 size=700x278
2026-12-02 09:35:15 UTC  CROP  P27 P27_c02.jpg scan_box=1256,1656,1647,1748 size=700x165
2026-12-02 09:35:16 UTC  CROP  P29 P29_c01.jpg scan_box=240,1838,350,1914 size=700x484 on=G05
2026-12-02 09:35:16 UTC  CROP  P30 P30_c01.jpg scan_box=694,1976,1341,2185 size=700x226
2026-12-02 09:36:52 UTC  READINGS  places=19 letters=38 seen_sha256=d4ff11ee2cd62d8da9ea0e5ebef7d167a89bc7de7278d4517509ac8905c766e5
2026-12-02 09:41:04 UTC  APPLY  places=19 changed=11 page_sha256=87d7e0cacc5bdf78592bffff617842100d580b69a8e81f23b828a71873ab524a answers_sha256=a6752a0a4b92c42f38d7454ce463c51640e6f2c8fdd184bea619e09c0e432768 unknown_commands=0
2026-12-02 09:41:04 UTC  DONE-NOT-YET  2 missing
2026-12-02 09:41:27 UTC  CROP  X03 X03_c01.jpg scan_box=139,88,194,213 size=308x700 on=G01
2026-12-02 09:41:27 UTC  CROP  X04 X04_c01.jpg scan_box=148,452,201,740 size=129x700 on=G02
2026-12-02 09:41:46 UTC  APPLY  places=19 changed=11 page_sha256=87d7e0cacc5bdf78592bffff617842100d580b69a8e81f23b828a71873ab524a answers_sha256=a6752a0a4b92c42f38d7454ce463c51640e6f2c8fdd184bea619e09c0e432768 unknown_commands=0
2026-12-02 09:41:46 UTC  DONE  all conditions hold
2026-12-02 09:44:38 UTC  APPLY  places=19 changed=11 page_sha256=87d7e0cacc5bdf78592bffff617842100d580b69a8e81f23b828a71873ab524a answers_sha256=5a82b8cca348f9a08942dc23b306126e478e900868b6edef94a9ed0ef406ab76 unknown_commands=0
2026-12-02 09:44:39 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
