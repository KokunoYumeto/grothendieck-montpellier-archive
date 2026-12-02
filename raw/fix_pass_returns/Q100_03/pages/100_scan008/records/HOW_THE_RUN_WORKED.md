# How the run worked: Q100_03_100_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_03_100_008

Page: cote 100, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:50 UTC  PLACES  places=2 pictures=4 his=0 placed_by_map=17
2026-12-02 12:33:12 UTC  CROP  P19 P19_c01.jpg scan_box=1515,1741,1590,1833 size=571x700 on=G04
2026-12-02 12:33:13 UTC  CROP  P20 P20_c01.jpg scan_box=1382,602,1696,956 size=621x700 on=G01
2026-12-02 12:33:13 UTC  CROP  P17 P17_c01.jpg scan_box=668,298,1267,491 size=700x226 on=page.jpg
2026-12-02 12:33:56 UTC  READINGS  places=2 letters=4 seen_sha256=33c23e6b6dea06b8a766f57022b2c9fd09c58f2507e50ca22ea91f841b7c21c0
2026-12-02 12:34:57 UTC  CROP  P19 P19_c02.jpg scan_box=1393,607,1655,859 size=700x673 on=G01
2026-12-02 12:36:38 UTC  APPLY  places=2 changed=1 page_sha256=3691ebdc6cead8f44e41d0682d3e9ab699755f64fa0b1adfda698db3772f74a7 answers_sha256=2e91eeceff4b56c5eb68f8afb44e98a4725d6a9169141d044d8d418735e00552 unknown_commands=0
2026-12-02 12:36:38 UTC  DONE  all conditions hold
2026-12-02 13:13:25 UTC  APPLY  places=2 changed=1 page_sha256=3691ebdc6cead8f44e41d0682d3e9ab699755f64fa0b1adfda698db3772f74a7 answers_sha256=948d31ad48972910f006b0e85801d4a01e370d7ec6b80fb3d678e6298e184bd8 unknown_commands=0
2026-12-02 13:13:25 UTC  DONE  all conditions hold
2026-12-02 13:16:18 UTC  DONE  all conditions hold
```
