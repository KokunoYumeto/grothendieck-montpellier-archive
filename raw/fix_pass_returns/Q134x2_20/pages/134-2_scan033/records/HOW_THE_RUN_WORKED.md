# How the run worked: Q134x2_20_134-2_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_20_134-2_033

Page: cote 134-2, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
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
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:44:30 UTC  PLACES  places=5 pictures=7 his=0 placed_by_map=50
2026-12-02 13:45:26 UTC  CROP  P01 P01_c01.jpg scan_box=180,166,264,230 size=700x533
2026-12-02 13:45:26 UTC  CROP  P09 P09_c01.jpg scan_box=1402,407,1556,466 size=700x268
2026-12-02 13:45:26 UTC  CROP  P21 P21_c01.jpg scan_box=795,753,898,831 size=700x530
2026-12-02 13:45:26 UTC  CROP  P26 P26_c01.jpg scan_box=318,1027,377,1084 size=700x676
2026-12-02 13:45:26 UTC  CROP  P30 P30_c01.jpg scan_box=1066,1196,1153,1246 size=700x402
2026-12-02 13:45:27 UTC  CROP  P04 P04_c01.jpg scan_box=772,235,864,297 size=700x472 on=G01
2026-12-02 13:46:48 UTC  READINGS  places=5 letters=5 seen_sha256=c0d47038aa17797ddf316dc3705d9f91178b46c97e0cb01fc78352b350ae2f5f
2026-12-02 13:49:42 UTC  CROP  X02 X02_c01.jpg scan_box=216,1723,358,1768 size=700x222 on=G06
2026-12-02 13:52:28 UTC  APPLY  places=5 changed=6 page_sha256=ab75b16b277439133333955afe4c937a3feba5d84d2c9d5c11e9c775803798e7 answers_sha256=271d85a2ae3fbc6ea3cb7f342502be7c57538c4574e1497b93473a6e0beb551c unknown_commands=0
2026-12-02 13:52:28 UTC  DONE  all conditions hold
2026-12-02 13:55:12 UTC  APPLY  places=5 changed=6 page_sha256=ab75b16b277439133333955afe4c937a3feba5d84d2c9d5c11e9c775803798e7 answers_sha256=f8fe304de7c709f911913976a03cc2efd13603ce77771ecc7f1ecb62329b1c73 unknown_commands=0
2026-12-02 13:55:12 UTC  DONE  all conditions hold
2026-12-02 14:19:22 UTC  DONE  all conditions hold
```
