# How the run worked: Q157x5_70_157-5_354

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_70_157-5_354

Page: cote 157-5, scan 354. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:15 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=14
2026-12-03 15:49:55 UTC  CROP  P02 P02_c01.jpg scan_box=946,147,1075,208 size=700x331
2026-12-03 15:49:55 UTC  CROP  P05 P05_c01.jpg scan_box=629,361,821,476 size=700x419
2026-12-03 15:49:55 UTC  CROP  P06 P06_c01.jpg scan_box=631,586,735,680 size=700x633
2026-12-03 15:49:55 UTC  CROP  P07 P07_c01.jpg scan_box=265,868,871,990 size=700x141
2026-12-03 15:49:55 UTC  CROP  P08 P08_c01.jpg scan_box=954,887,1170,990 size=700x334
2026-12-03 15:49:56 UTC  CROP  P12 P12_c01.jpg scan_box=1233,1329,1322,1425 size=649x700
2026-12-03 15:49:56 UTC  CROP  P15 P15_c01.jpg scan_box=0,1883,553,2335 size=700x572 on=page.jpg
2026-12-03 15:51:23 UTC  CROP  P07 P07_c02.jpg scan_box=887,825,1420,922 size=700x127
2026-12-03 15:52:20 UTC  CROP  P15 P15_c02.jpg scan_box=116,1923,412,2199 size=700x653 on=page.jpg
2026-12-03 15:52:51 UTC  CROP  P15 P15_c03.jpg scan_box=128,2031,501,2311 size=700x525 on=page.jpg
2026-12-03 15:53:31 UTC  READINGS  places=7 letters=7 seen_sha256=7d7b26b206787ec6ef85a5ce97c357239760b7a7792f79ee21c2f59428d9d8e0
2026-12-03 15:55:45 UTC  CROP  X01 X01_c01.jpg scan_box=184,2127,501,2283 size=700x344 on=page.jpg
2026-12-03 15:58:29 UTC  APPLY  places=7 changed=8 page_sha256=de0b8b594e66ff42bd2758fc03d9312e50e68a9358a80c3d1b3ba33e43997641 answers_sha256=00e20965c947ead909218e2c5a74cf407b1b80aa110cab7e74bda492cf865780 unknown_commands=0
2026-12-03 15:58:29 UTC  DONE  all conditions hold
2026-12-03 16:00:32 UTC  DONE  all conditions hold
```
