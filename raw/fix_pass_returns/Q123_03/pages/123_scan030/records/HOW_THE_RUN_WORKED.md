# How the run worked: Q123_03_123_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_03_123_030

Page: cote 123, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:25 UTC  PLACES  places=5 pictures=6 his=0 placed_by_map=12
2026-12-03 15:32:37 UTC  CROP  P01 P01_c01.jpg scan_box=531,231,697,284 size=700x223
2026-12-03 15:32:38 UTC  CROP  P05 P05_c01.jpg scan_box=1109,629,1312,704 size=700x259
2026-12-03 15:32:38 UTC  CROP  P06 P06_c01.jpg scan_box=616,765,954,835 size=700x145
2026-12-03 15:32:38 UTC  CROP  P10 P10_c01.jpg scan_box=971,1449,1183,1601 size=700x502
2026-12-03 15:32:38 UTC  CROP  P10 P10_c02.jpg scan_box=229,1416,428,1517 size=700x355
2026-12-03 15:32:39 UTC  CROP  P11 P11_c01.jpg scan_box=640,1742,968,1823 size=700x173
2026-12-03 15:32:39 UTC  CROP  P11 P11_c02.jpg scan_box=236,1747,430,1820 size=700x263
2026-12-03 15:32:39 UTC  CROP  P12 P12_c01.jpg scan_box=903,1893,964,1946 size=700x608
2026-12-03 15:33:52 UTC  READINGS  places=5 letters=5 seen_sha256=5192ab33df06534969358741db6808b64623ed9d791b9bda48c24d7ec1c8229e
2026-12-03 15:36:00 UTC  APPLY  places=5 changed=5 page_sha256=ac172937ef99dfa92f0fc845f8e40b4499e36a2443fab6fd3e2547ff6b7e309b answers_sha256=b8ab46d5f3d4b3d362b563a1db00634860f252f8198590b2a5822233cfcb6c99 unknown_commands=0
2026-12-03 15:36:00 UTC  DONE  all conditions hold
2026-12-03 16:02:12 UTC  DONE  all conditions hold
```
