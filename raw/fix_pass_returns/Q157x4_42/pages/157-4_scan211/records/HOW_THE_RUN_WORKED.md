# How the run worked: Q157x4_42_157-4_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_42_157-4_211

Page: cote 157-4, scan 211. Written by tools/done.py from out/progress.log, 2026-12-03 17:27:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:25:33 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=14
2026-12-03 17:26:01 UTC  CROP  P07 P07_c01.jpg scan_box=242,1148,318,1228 size=665x700
2026-12-03 17:26:02 UTC  CROP  P09 P09_c01.jpg scan_box=913,1174,1050,1275 size=700x516
2026-12-03 17:26:02 UTC  CROP  P11 P11_c01.jpg scan_box=498,1339,681,1414 size=700x287
2026-12-03 17:26:03 UTC  CROP  P12 P12_c01.jpg scan_box=1211,1298,1441,1406 size=700x329
2026-12-03 17:26:03 UTC  CROP  P08 P08_c01.jpg scan_box=242,1258,396,1339 size=700x368
2026-12-03 17:26:04 UTC  CROP  P14 P14_c01.jpg scan_box=1280,1821,1668,2013 size=700x346 on=page.jpg
2026-12-03 17:26:44 UTC  READINGS  places=4 letters=4 seen_sha256=2fb712cc80673a10141bb4cf743af1f934f924d9992cd706c129fc77b2043533
2026-12-03 17:27:49 UTC  APPLY  places=4 changed=3 page_sha256=068cd455290785cbc8f7afbef3c46e564e7d7cf53b9dce15c4185d87199868e0 answers_sha256=f3fa3ef555417d78f642ff05e7d8b98ba5f4f0cf6b8c83292a60f0073eef6384 unknown_commands=0
2026-12-03 17:27:50 UTC  DONE  all conditions hold
```
