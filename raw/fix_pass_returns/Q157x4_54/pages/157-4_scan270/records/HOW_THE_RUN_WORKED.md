# How the run worked: Q157x4_54_157-4_270

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_54_157-4_270

Page: cote 157-4, scan 270. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P08 (none (G02 x0.76)).

## The log

```
2026-12-03 15:21:16 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=19
2026-12-03 15:22:35 UTC  CROP  P01 P01_c01.jpg scan_box=503,165,630,226 size=700x336
2026-12-03 15:22:36 UTC  CROP  P02 P02_c01.jpg scan_box=744,199,819,261 size=700x579
2026-12-03 15:22:36 UTC  CROP  P05 P05_c01.jpg scan_box=443,627,667,728 size=700x316
2026-12-03 15:22:36 UTC  CROP  P10 P10_c01.jpg scan_box=1183,1113,1419,1207 size=700x279
2026-12-03 15:22:37 UTC  CROP  P12 P12_c01.jpg scan_box=632,1332,1073,1435 size=700x163
2026-12-03 15:22:37 UTC  CROP  P13 P13_c01.jpg scan_box=225,1496,416,1605 size=700x399
2026-12-03 15:22:37 UTC  CROP  P15 P15_c01.jpg scan_box=1088,1480,1255,1565 size=700x356
2026-12-03 15:22:37 UTC  CROP  P18 P18_c01.jpg scan_box=1057,1532,1510,1704 size=700x266
2026-12-03 15:22:38 UTC  CROP  P19 P19_c01.jpg scan_box=274,1821,621,1975 size=700x311
2026-12-03 15:22:38 UTC  CROP  P20 P20_c01.jpg scan_box=11,139,538,618 size=700x636 on=page.jpg
2026-12-03 15:22:38 UTC  CROP  P20 P20_c02.jpg scan_box=7,522,594,1029 size=700x605 on=page.jpg
2026-12-03 15:22:39 UTC  CROP  P20 P20_c03.jpg scan_box=7,928,598,1503 size=700x681 on=page.jpg
2026-12-03 15:24:28 UTC  READINGS  places=10 letters=10 seen_sha256=6db308c475a92fab39d95b40bf68e35a5c9e5b6659e3702b7d692b6e266137ba
2026-12-03 15:25:35 UTC  CROP  P20 P20_c04.jpg scan_box=15,386,594,949 size=700x681 on=page.jpg
2026-12-03 15:25:35 UTC  CROP  X01 X01_c01.jpg scan_box=865,967,1328,1068 size=700x153 on=G03
2026-12-03 15:27:34 UTC  APPLY  places=10 changed=8 page_sha256=042d6a155db7331664e5d9ce0c38150e44eabcf2c021f01f24327fcdcf0997fc answers_sha256=8880c6451389899766dcd083dc5931b2766cd2e61e6e0e6307ca5499ada7faf8 unknown_commands=0
2026-12-03 15:27:34 UTC  DONE  all conditions hold
```
