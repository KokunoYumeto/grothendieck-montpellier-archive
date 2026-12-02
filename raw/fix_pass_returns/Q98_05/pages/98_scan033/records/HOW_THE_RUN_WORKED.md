# How the run worked: Q98_05_98_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_05_98_033

Page: cote 98, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:09 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=21
2026-12-02 11:31:32 UTC  CROP  P01 P01_c01.jpg scan_box=352,62,686,162 size=700x210
2026-12-02 11:31:32 UTC  CROP  P03 P03_c01.jpg scan_box=1013,171,1211,274 size=700x364
2026-12-02 11:31:32 UTC  CROP  P06 P06_c01.jpg scan_box=1119,297,1350,382 size=700x258
2026-12-02 11:31:32 UTC  CROP  P11 P11_c01.jpg scan_box=923,492,1247,599 size=700x231
2026-12-02 11:31:32 UTC  CROP  P12 P12_c01.jpg scan_box=655,605,1022,714 size=700x208
2026-12-02 11:31:33 UTC  CROP  P16 P16_c01.jpg scan_box=697,1076,920,1146 size=700x220
2026-12-02 11:31:33 UTC  CROP  P17 P17_c01.jpg scan_box=1490,1055,1679,1176 size=700x448
2026-12-02 11:31:33 UTC  CROP  P18 P18_c01.jpg scan_box=400,1149,821,1254 size=700x175
2026-12-02 11:31:33 UTC  CROP  P18 P18_c02.jpg scan_box=871,1149,1590,1273 size=700x121
2026-12-02 11:31:33 UTC  CROP  P19 P19_c01.jpg scan_box=585,1283,665,1371 size=636x700
2026-12-02 11:31:33 UTC  CROP  P21 P21_c01.jpg scan_box=918,1837,1319,1935 size=700x171
2026-12-02 11:31:34 UTC  CROP  P22 P22_c01.jpg scan_box=30,606,408,1294 size=385x700
2026-12-02 11:32:49 UTC  READINGS  places=11 letters=22 seen_sha256=295fbecc8e6cd709771905677c9ffc55853c435c89937985fb3bd2d803e9421f
2026-12-02 11:34:16 UTC  CROP  P03 P03_c02.jpg scan_box=827,193,914,251 size=700x467
2026-12-02 11:34:17 UTC  CROP  P22 P22_c02.jpg scan_box=68,980,396,1294 size=700x670
2026-12-02 11:34:17 UTC  CROP  X01 X01_c01.jpg scan_box=1385,200,1500,270 size=700x426 on=G01
2026-12-02 11:38:04 UTC  APPLY  places=11 changed=10 page_sha256=2296c7f42fcc0af410af11937a431d72e5c9019a19f47e12b6116bd73c0434aa answers_sha256=8a84599a429099994e2a27d6fd0815b97aa923dc9f798ae6f5e386e17ccae4e8 unknown_commands=0
2026-12-02 11:38:04 UTC  DONE  all conditions hold
2026-12-02 12:09:11 UTC  DONE  all conditions hold
```
