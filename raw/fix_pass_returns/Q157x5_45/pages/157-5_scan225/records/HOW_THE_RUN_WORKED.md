# How the run worked: Q157x5_45_157-5_225

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_45_157-5_225

Page: cote 157-5, scan 225. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:30 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=21
2026-12-03 15:21:27 UTC  CROP  P06 P06_c01.jpg scan_box=232,406,376,498 size=700x447
2026-12-03 15:21:28 UTC  CROP  P08 P08_c01.jpg scan_box=769,507,1146,653 size=700x271
2026-12-03 15:21:28 UTC  CROP  P12 P12_c01.jpg scan_box=1015,853,1590,960 size=700x130
2026-12-03 15:21:29 UTC  CROP  P14 P14_c01.jpg scan_box=994,1356,1118,1450 size=700x531
2026-12-03 15:21:29 UTC  CROP  P15 P15_c01.jpg scan_box=728,1667,875,1810 size=700x681
2026-12-03 15:21:29 UTC  CROP  P16 P16_c01.jpg scan_box=958,1632,1214,1754 size=700x334
2026-12-03 15:21:29 UTC  CROP  P20 P20_c01.jpg scan_box=636,2140,974,2243 size=700x213
2026-12-03 15:21:30 UTC  CROP  P22 P22_c01.jpg scan_box=15,458,469,1130 size=473x700 on=G03
2026-12-03 15:21:30 UTC  CROP  X01 X01_c01.jpg scan_box=1230,754,1367,810 size=700x286 on=G02
2026-12-03 15:22:59 UTC  READINGS  places=8 letters=8 seen_sha256=4a5cff3d88dd8e6294dec7d63f87e9fb79cbb66a8e04edc7641fb20e8e646956
2026-12-03 15:23:20 UTC  CROP  P20 P20_c02.jpg scan_box=439,2154,684,2250 size=700x274
2026-12-03 15:23:20 UTC  CROP  P22 P22_c02.jpg scan_box=205,615,413,836 size=659x700 on=G03
2026-12-03 15:26:11 UTC  APPLY  places=8 changed=9 page_sha256=4519fb0c8a771c445fd0bd2bdea4a8849da101a53942c355d34284cffd8de12b answers_sha256=10e68ae469794c4660c96b642095045b7ec27cfd922d6c4602a7a80f72c90cd0 unknown_commands=0
2026-12-03 15:26:12 UTC  DONE  all conditions hold
```
