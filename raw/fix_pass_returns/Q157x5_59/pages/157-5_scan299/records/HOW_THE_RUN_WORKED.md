# How the run worked: Q157x5_59_157-5_299

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_59_157-5_299

Page: cote 157-5, scan 299. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:44:13 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=18
2026-12-03 18:44:59 UTC  CROP  P04 P04_c01.jpg scan_box=392,365,516,466 size=700x570
2026-12-03 18:44:59 UTC  CROP  P05 P05_c01.jpg scan_box=636,341,857,465 size=700x393
2026-12-03 18:44:59 UTC  CROP  P09 P09_c01.jpg scan_box=1420,538,1555,616 size=700x404
2026-12-03 18:44:59 UTC  CROP  P10 P10_c01.jpg scan_box=950,699,1194,816 size=700x336
2026-12-03 18:44:59 UTC  CROP  P11 P11_c01.jpg scan_box=1170,815,1316,908 size=700x446
2026-12-03 18:46:13 UTC  CROP  P05 P05_c02.jpg scan_box=1402,125,1637,186 size=700x182
2026-12-03 18:46:13 UTC  CROP  P11 P11_c02.jpg scan_box=1086,1165,1258,1254 size=700x362
2026-12-03 18:46:26 UTC  READINGS  places=5 letters=5 seen_sha256=afc3224db1ee3ea80b5c590ea20613262c32553d4f9bc02732938dabb1f3e302
2026-12-03 18:47:28 UTC  CROP  X01 X01_c01.jpg scan_box=1359,1083,1479,1172 size=700x519 on=G02
2026-12-03 18:48:58 UTC  APPLY  places=5 changed=4 page_sha256=74c95d56388173abd082d3e08fab2e168fe382efcf3ce1914b891b4a6a4cb6ab answers_sha256=af7374b51b28f3e7672cda269e3aa282df2aa2ceb6d0075440a82aa748ad6611 unknown_commands=0
2026-12-03 18:48:59 UTC  DONE  all conditions hold
2026-12-03 18:49:19 UTC  DONE  all conditions hold
```
