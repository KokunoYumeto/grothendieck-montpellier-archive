# How the run worked: Q19_11_19_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_11_19_062

Page: cote 19, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:18 UTC  PLACES  places=16 pictures=2 his=0 placed_by_map=19
2026-12-02 08:45:49 UTC  CROP  P01 P01_c01.jpg scan_box=253,89,360,184 size=700x621
2026-12-02 08:45:49 UTC  CROP  P02 P02_c01.jpg scan_box=845,129,936,178 size=700x377
2026-12-02 08:45:49 UTC  CROP  P03 P03_c01.jpg scan_box=407,217,485,292 size=700x673
2026-12-02 08:45:49 UTC  CROP  P04 P04_c01.jpg scan_box=578,161,1049,233 size=700x107
2026-12-02 08:45:50 UTC  CROP  P05 P05_c01.jpg scan_box=309,284,381,348 size=700x622
2026-12-02 08:45:50 UTC  CROP  P06 P06_c01.jpg scan_box=409,298,474,359 size=700x657
2026-12-02 08:45:50 UTC  CROP  P07 P07_c01.jpg scan_box=608,263,893,328 size=700x160
2026-12-02 08:45:50 UTC  CROP  P08 P08_c01.jpg scan_box=1063,254,1310,327 size=700x207
2026-12-02 08:45:50 UTC  CROP  P09 P09_c01.jpg scan_box=411,352,473,412 size=700x677
2026-12-02 08:45:50 UTC  CROP  P10 P10_c01.jpg scan_box=732,340,935,390 size=700x172
2026-12-02 08:45:51 UTC  CROP  P11 P11_c01.jpg scan_box=1121,345,1325,397 size=700x178
2026-12-02 08:45:51 UTC  CROP  P12 P12_c01.jpg scan_box=682,390,929,454 size=700x181
2026-12-02 08:45:51 UTC  CROP  P13 P13_c01.jpg scan_box=946,389,1224,450 size=700x154
2026-12-02 08:45:51 UTC  CROP  P14 P14_c01.jpg scan_box=1248,392,1447,454 size=700x218
2026-12-02 08:45:51 UTC  CROP  P18 P18_c01.jpg scan_box=1411,444,1510,500 size=700x396
2026-12-02 08:45:52 UTC  CROP  P19 P19_c01.jpg scan_box=712,522,801,573 size=700x401
2026-12-02 08:46:22 UTC  READINGS  places=16 letters=32 seen_sha256=2e2ad18847ab3007ad555b573ec25a0e51966911d256c7bec8488985a4b130b0
2026-12-02 08:48:02 UTC  APPLY  places=16 changed=3 page_sha256=02bb0c2dc1520c206efb80a188e17568b236f79b331bcb1a559b160b13bdeb03 answers_sha256=8a6d14ead7dfad984e4ae0b171f9b6dcd1bc1368e5fa3e60be2e2eb7e64af3f8 unknown_commands=0
2026-12-02 08:48:02 UTC  DONE  all conditions hold
2026-12-02 09:07:01 UTC  DONE  all conditions hold
```
