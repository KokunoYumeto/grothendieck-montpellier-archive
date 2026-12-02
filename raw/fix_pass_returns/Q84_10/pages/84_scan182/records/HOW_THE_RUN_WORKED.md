# How the run worked: Q84_10_84_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_10_84_182

Page: cote 84, scan 182. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:45:01 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-02 09:45:44 UTC  CROP  P01 P01_c01.jpg scan_box=291,16,708,135 size=700x200
2026-12-02 09:45:44 UTC  CROP  P01 P01_c02.jpg scan_box=332,132,769,267 size=700x216
2026-12-02 09:45:44 UTC  CROP  P02 P02_c01.jpg scan_box=612,342,1028,446 size=700x175
2026-12-02 09:45:45 UTC  CROP  P03 P03_c01.jpg scan_box=325,381,514,514 size=700x493
2026-12-02 09:45:45 UTC  CROP  P04 P04_c01.jpg scan_box=210,505,571,619 size=700x221
2026-12-02 09:45:45 UTC  CROP  P05 P05_c01.jpg scan_box=216,710,316,786 size=700x532
2026-12-02 09:45:45 UTC  CROP  P06 P06_c01.jpg scan_box=425,654,1023,794 size=700x164
2026-12-02 09:45:45 UTC  CROP  P06 P06_c02.jpg scan_box=1325,581,1689,727 size=700x281
2026-12-02 09:45:45 UTC  CROP  P06 P06_c03.jpg scan_box=951,714,1446,847 size=700x188
2026-12-02 09:45:45 UTC  CROP  P07 P07_c01.jpg scan_box=219,894,503,1094 size=700x493
2026-12-02 09:45:46 UTC  CROP  P07 P07_c02.jpg scan_box=218,1086,517,1346 size=700x609
2026-12-02 09:45:46 UTC  CROP  P07 P07_c03.jpg scan_box=576,790,830,1296 size=351x700
2026-12-02 09:45:46 UTC  CROP  P08 P08_c01.jpg scan_box=1046,1356,1279,1463 size=700x321
2026-12-02 09:45:46 UTC  CROP  P09 P09_c01.jpg scan_box=345,1447,629,1599 size=700x375
2026-12-02 09:45:46 UTC  CROP  P11 P11_c01.jpg scan_box=824,265,1180,347 size=700x161 on=G01
2026-12-02 09:46:32 UTC  READINGS  places=9 letters=16 seen_sha256=bd77686df191f7a248dae5116b2637aecfc0ca3c93ac43c851f2a9a624f9e7e1
2026-12-02 09:48:33 UTC  CROP-REFUSED  P02 used=15 cap=15
2026-12-02 09:49:43 UTC  APPLY  places=9 changed=7 page_sha256=b6a690f7eee231fdd89d03f8c095510769ea42d5c225728dd91a2e7d4b82840b answers_sha256=40bc3fb6a3fbb82ea7922fd5b429a0e7e5b8fb77cf2e6fcf585418772a9d680f unknown_commands=0
2026-12-02 09:49:43 UTC  DONE  all conditions hold
2026-12-02 09:52:00 UTC  DONE  all conditions hold
```
