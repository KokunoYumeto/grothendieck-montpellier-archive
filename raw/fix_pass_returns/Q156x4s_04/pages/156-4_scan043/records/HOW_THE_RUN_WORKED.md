# How the run worked: Q156x4s_04_156-4_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_04_156-4_043

Page: cote 156-4, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 16:26:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:05:01 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-02 16:22:07 UTC  CROP  P03 P03_c01.jpg scan_box=1054,135,1636,266 size=700x158
2026-12-02 16:22:08 UTC  CROP  P04 P04_c01.jpg scan_box=697,339,882,408 size=700x261
2026-12-02 16:22:08 UTC  CROP  P08 P08_c01.jpg scan_box=1156,703,1247,762 size=700x454
2026-12-02 16:22:09 UTC  CROP  P09 P09_c01.jpg scan_box=1169,742,1394,815 size=700x227
2026-12-02 16:22:09 UTC  CROP  P10 P10_c01.jpg scan_box=297,878,592,990 size=700x266
2026-12-02 16:22:10 UTC  CROP  P11 P11_c01.jpg scan_box=943,962,1032,1036 size=700x582
2026-12-02 16:22:10 UTC  CROP  P12 P12_c01.jpg scan_box=1329,944,1612,1053 size=700x270
2026-12-02 16:22:11 UTC  CROP  P13 P13_c01.jpg scan_box=1334,1059,1426,1137 size=700x593
2026-12-02 16:22:11 UTC  CROP  P14 P14_c01.jpg scan_box=293,1508,527,1593 size=700x254
2026-12-02 16:22:11 UTC  CROP  P15 P15_c01.jpg scan_box=514,1667,788,1767 size=700x255
2026-12-02 16:22:12 UTC  CROP  P16 P16_c01.jpg scan_box=940,1649,1079,1732 size=700x418
2026-12-02 16:22:12 UTC  CROP  P17 P17_c01.jpg scan_box=540,1762,793,1857 size=700x263
2026-12-02 16:22:13 UTC  CROP  P18 P18_c01.jpg scan_box=1182,1700,1510,1826 size=700x269
2026-12-02 16:22:13 UTC  CROP  P19 P19_c01.jpg scan_box=322,1858,614,1974 size=700x278
2026-12-02 16:22:14 UTC  CROP  X01 X01_c01.jpg scan_box=430,78,913,153 size=700x109 on=G01
2026-12-02 16:22:14 UTC  CROP  X02 X02_c01.jpg scan_box=1122,121,1647,180 size=700x79 on=G01
2026-12-02 16:22:56 UTC  READINGS  places=14 letters=26 seen_sha256=547664a4de8db9c00494c2392cc6aded5d9d57d2bd741481983a5478d30f1d25
2026-12-02 16:25:09 UTC  APPLY  places=14 changed=5 page_sha256=ef4554741ad142d09dc564c648d53727fc6ba49060df021a8477b2b4ba92d378 answers_sha256=ef5c4a4af6aa50fb32153e9fcf2ff51c4874de08c58bd34f2a8a18e7cad8f9b8 unknown_commands=0
2026-12-02 16:25:09 UTC  DONE  all conditions hold
2026-12-02 16:26:43 UTC  DONE  all conditions hold
```
