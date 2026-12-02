# How the run worked: Q22_01_22_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_01_22_004

Page: cote 22, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:02 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=9
2026-12-02 12:33:53 UTC  CROP  P10 P10_c01.jpg scan_box=976,272,1090,371 size=700x608 on=G01
2026-12-02 12:33:53 UTC  CROP  P11 P11_c01.jpg scan_box=1436,712,1706,808 size=700x249 on=G03
2026-12-02 12:33:53 UTC  CROP  P13 P13_c01.jpg scan_box=1369,895,1590,1026 size=700x415
2026-12-02 12:33:54 UTC  CROP  P14 P14_c01.jpg scan_box=1076,54,1389,154 size=700x224
2026-12-02 12:34:10 UTC  READINGS  places=5 letters=10 seen_sha256=7be0565fdf202486da7396dd7b62f5c0045f0a41f7627bcdd912bb85321b1ab9
2026-12-02 12:34:51 UTC  CROP  X01 X01_c01.jpg scan_box=1006,832,1364,885 size=700x104 on=G03
2026-12-02 12:34:51 UTC  CROP  P08 P08_c01.jpg scan_box=459,1237,630,1282 size=700x184 on=G04
2026-12-02 12:34:51 UTC  CROP  P15 P15_c01.jpg scan_box=1447,810,1555,907 size=700x629
2026-12-02 12:35:35 UTC  APPLY  places=5 changed=3 page_sha256=7d569135b6d96b1156fae3f31174ec309dfbb46b185d2c24e2b22a7c82290e7c answers_sha256=e4b513b4a27a9585c3fba65e6c01a8f1dc535cb634736b6e893dcf1307c67d6f unknown_commands=0
2026-12-02 12:35:35 UTC  DONE  all conditions hold
2026-12-02 12:59:33 UTC  DONE  all conditions hold
```
