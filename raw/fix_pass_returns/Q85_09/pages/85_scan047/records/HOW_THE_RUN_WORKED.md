# How the run worked: Q85_09_85_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_09_85_047

Page: cote 85, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:27:55 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=22
2026-12-02 11:28:59 UTC  CROP  P03 P03_c01.jpg scan_box=1549,167,1647,256 size=700x636
2026-12-02 11:28:59 UTC  CROP  P05 P05_c01.jpg scan_box=438,294,906,358 size=700x96
2026-12-02 11:28:59 UTC  CROP  P08 P08_c01.jpg scan_box=1040,899,1356,960 size=700x135
2026-12-02 11:28:59 UTC  CROP  P11 P11_c01.jpg scan_box=587,1080,718,1135 size=700x294
2026-12-02 11:29:00 UTC  CROP  P12 P12_c01.jpg scan_box=821,1351,1154,1416 size=700x137
2026-12-02 11:29:00 UTC  CROP  P13 P13_c01.jpg scan_box=499,1435,578,1509 size=700x656
2026-12-02 11:29:00 UTC  CROP  P15 P15_c01.jpg scan_box=1303,1401,1478,1495 size=700x376
2026-12-02 11:29:00 UTC  CROP  P17 P17_c01.jpg scan_box=1051,1555,1574,1662 size=700x143
2026-12-02 11:30:15 UTC  READINGS  places=8 letters=14 seen_sha256=dbad338dcd417781a0c4a8ab003e3ad14a59a02e4c32dc1a6656b143d9460589
2026-12-02 11:32:02 UTC  CROP  X01 X01_c01.jpg scan_box=855,547,992,627 size=700x409 on=G02
2026-12-02 11:32:02 UTC  CROP  X02 X02_c01.jpg scan_box=840,56,1051,145 size=700x295 on=G01
2026-12-02 11:33:11 UTC  APPLY  places=8 changed=5 page_sha256=916d3c88e050b1a1f81bbba2c947e6105fd90baffa35bb9a0a35d5e156580dcc answers_sha256=c0f4bf1db2f4a95cfd21b6f82943f922af301ba69654adc4973c163b7fe0b55d unknown_commands=0
2026-12-02 11:33:11 UTC  DONE  all conditions hold
2026-12-02 12:07:20 UTC  DONE  all conditions hold
```
