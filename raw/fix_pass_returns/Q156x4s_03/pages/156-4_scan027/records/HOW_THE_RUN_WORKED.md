# How the run worked: Q156x4s_03_156-4_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_03_156-4_027

Page: cote 156-4, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:35:52 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-02 15:37:05 UTC  CROP  P01 P01_c01.jpg scan_box=282,94,445,165 size=700x305
2026-12-02 15:37:05 UTC  CROP  P03 P03_c01.jpg scan_box=945,184,1300,259 size=700x148
2026-12-02 15:37:05 UTC  CROP  P04 P04_c01.jpg scan_box=575,272,735,353 size=700x354
2026-12-02 15:37:05 UTC  CROP  P04 P04_c02.jpg scan_box=748,285,896,403 size=700x558
2026-12-02 15:37:05 UTC  CROP  P06 P06_c01.jpg scan_box=849,606,1169,800 size=700x424
2026-12-02 15:37:05 UTC  CROP  P07 P07_c01.jpg scan_box=468,836,617,915 size=700x371
2026-12-02 15:37:06 UTC  CROP  P09 P09_c01.jpg scan_box=1091,888,1571,973 size=700x124
2026-12-02 15:37:06 UTC  CROP  P10 P10_c01.jpg scan_box=816,973,983,1067 size=700x394
2026-12-02 15:37:06 UTC  CROP  P11 P11_c01.jpg scan_box=287,1120,556,1177 size=700x148
2026-12-02 15:37:06 UTC  CROP  P12 P12_c01.jpg scan_box=627,1174,1260,1312 size=700x153
2026-12-02 15:37:06 UTC  CROP  P13 P13_c01.jpg scan_box=514,1318,844,1396 size=700x165
2026-12-02 15:37:06 UTC  CROP  P14 P14_c01.jpg scan_box=292,1422,513,1482 size=700x190
2026-12-02 15:37:07 UTC  CROP  P15 P15_c01.jpg scan_box=1277,1546,1575,1635 size=700x209
2026-12-02 15:37:07 UTC  CROP  P16 P16_c01.jpg scan_box=806,1650,1187,1760 size=700x202
2026-12-02 15:37:07 UTC  CROP  P18 P18_c01.jpg scan_box=293,1976,587,2102 size=700x300
2026-12-02 15:37:07 UTC  CROP  P19 P19_c01.jpg scan_box=298,2059,713,2204 size=700x245
2026-12-02 15:37:07 UTC  CROP  P20 P20_c01.jpg scan_box=32,532,301,1094 size=335x700 on=G02
2026-12-02 15:37:08 UTC  CROP  X01 X01_c01.jpg scan_box=545,492,781,598 size=700x314 on=G02
2026-12-02 15:37:08 UTC  CROP  X02 X02_c01.jpg scan_box=1132,1742,1332,1849 size=700x374 on=G04
2026-12-02 15:38:56 UTC  READINGS  places=16 letters=17 seen_sha256=5e94f613ca7cb684e3f73b3e1ef0d849c5625da176070d1dd3dc8faeb381a04e
2026-12-02 15:43:00 UTC  APPLY  places=16 changed=14 page_sha256=a0d3b05a4fcfb9ed8355f53716172f13c55122db411af9d9d523dcdb68a08078 answers_sha256=34ccddaccd3bdd4f9a86d85bc4f615dd557e2f5fb68ccf58b3c84d01759813df unknown_commands=0
2026-12-02 15:43:00 UTC  DONE  all conditions hold
```
