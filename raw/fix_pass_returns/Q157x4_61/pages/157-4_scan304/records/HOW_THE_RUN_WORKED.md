# How the run worked: Q157x4_61_157-4_304

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_61_157-4_304

Page: cote 157-4, scan 304. Written by tools/done.py from out/progress.log, 2026-12-03 18:27:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:24:18 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=22
2026-12-03 18:24:48 UTC  CROP  P01 P01_c01.jpg scan_box=214,481,819,619 size=700x160
2026-12-03 18:24:49 UTC  CROP  P01 P01_c02.jpg scan_box=970,408,1526,597 size=700x238
2026-12-03 18:24:49 UTC  CROP  P03 P03_c01.jpg scan_box=359,725,606,843 size=700x334
2026-12-03 18:24:49 UTC  CROP  P08 P08_c01.jpg scan_box=478,862,971,985 size=700x175
2026-12-03 18:24:49 UTC  CROP  P11 P11_c01.jpg scan_box=338,1133,520,1251 size=700x454 on=G01
2026-12-03 18:24:49 UTC  CROP  P12 P12_c01.jpg scan_box=741,987,932,1130 size=700x524
2026-12-03 18:24:49 UTC  CROP  P13 P13_c01.jpg scan_box=1192,1096,1430,1203 size=700x315 on=G02
2026-12-03 18:24:49 UTC  CROP  P19 P19_c01.jpg scan_box=1046,1693,1214,1777 size=700x350
2026-12-03 18:24:50 UTC  CROP  P20 P20_c01.jpg scan_box=700,1855,923,1955 size=700x314
2026-12-03 18:24:50 UTC  CROP  P22 P22_c01.jpg scan_box=614,2203,724,2275 size=700x458
2026-12-03 18:24:50 UTC  CROP  P23 P23_c01.jpg scan_box=3,1074,450,1612 size=582x700 on=page.jpg
2026-12-03 18:25:29 UTC  READINGS  places=10 letters=10 seen_sha256=bf620f201f05092cbe340dc8f7f761fea89193206ba955977afbe4eef322e7e6
2026-12-03 18:26:36 UTC  CROP  P23 P23_c02.jpg scan_box=19,1219,355,1560 size=690x700 on=G02
2026-12-03 18:27:51 UTC  APPLY  places=10 changed=3 page_sha256=dfbe0a15eb677587b7716caf3e8d3144bfb5af9a1abbfc3ef19a0d4a2a21e5aa answers_sha256=933c6f00deb5ea1f862eab685fc7411f61c69ce98225b4ce118ff3abec74b002 unknown_commands=0
2026-12-03 18:27:51 UTC  DONE  all conditions hold
```
