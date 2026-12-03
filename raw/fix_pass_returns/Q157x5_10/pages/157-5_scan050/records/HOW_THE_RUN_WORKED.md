# How the run worked: Q157x5_10_157-5_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_10_157-5_050

Page: cote 157-5, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:46 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=31
2026-12-03 15:28:08 UTC  CROP  P01 P01_c01.jpg scan_box=695,18,775,83 size=700x569
2026-12-03 15:28:09 UTC  CROP  P04 P04_c01.jpg scan_box=854,163,1175,254 size=700x198
2026-12-03 15:28:09 UTC  CROP  P05 P05_c01.jpg scan_box=1407,154,1663,250 size=700x262
2026-12-03 15:28:09 UTC  CROP  P11 P11_c01.jpg scan_box=462,440,750,547 size=700x260
2026-12-03 15:28:10 UTC  CROP  P13 P13_c01.jpg scan_box=672,485,1171,594 size=700x153
2026-12-03 15:28:10 UTC  CROP  P17 P17_c01.jpg scan_box=1018,680,1657,824 size=700x158
2026-12-03 15:28:10 UTC  CROP  P18 P18_c01.jpg scan_box=288,895,637,1007 size=700x225
2026-12-03 15:28:11 UTC  CROP  P20 P20_c01.jpg scan_box=636,969,1250,1114 size=700x165
2026-12-03 15:28:11 UTC  CROP  P26 P26_c01.jpg scan_box=1383,1506,1656,1646 size=700x359
2026-12-03 15:28:12 UTC  CROP  P27 P27_c01.jpg scan_box=1114,1775,1394,1895 size=700x300
2026-12-03 15:28:12 UTC  CROP  P28 P28_c01.jpg scan_box=1419,1795,1670,1916 size=700x337
2026-12-03 15:28:12 UTC  CROP  P29 P29_c01.jpg scan_box=622,2080,742,2196 size=700x677
2026-12-03 15:28:12 UTC  CROP  P31 P31_c01.jpg scan_box=1137,2179,1634,2284 size=700x148
2026-12-03 15:30:33 UTC  READINGS  places=13 letters=13 seen_sha256=e72e1fa117b4e59c995ea168fc378b0384a1bcb4c52db3b3fed032fbb839c8b1
2026-12-03 15:31:36 UTC  CROP  X01 X01_c01.jpg scan_box=708,1370,842,1454 size=700x439 on=G03
2026-12-03 15:33:13 UTC  APPLY  places=13 changed=6 page_sha256=d7e4490653f372055cd4313941d4e760811dc0fced9b95dfa944a73c63cbe080 answers_sha256=90d88f974557e44d41e54716822e81aafd7b36cfe4acd16b0f6e43d3d8060751 unknown_commands=0
2026-12-03 15:33:14 UTC  DONE  all conditions hold
```
