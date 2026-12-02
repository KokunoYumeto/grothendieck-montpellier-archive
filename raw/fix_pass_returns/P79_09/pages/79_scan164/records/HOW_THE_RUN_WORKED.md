# How the run worked: P79_09_79_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_09_79_164

Page: cote 79, scan 164. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:35 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=16
2026-12-02 07:57:51 UTC  CROP  P01 P01_c01.jpg scan_box=329,156,392,241 size=519x700
2026-12-02 07:57:51 UTC  CROP  P02 P02_c01.jpg scan_box=761,134,1312,219 size=700x108
2026-12-02 07:57:51 UTC  CROP  P03 P03_c01.jpg scan_box=536,316,727,445 size=700x473
2026-12-02 07:57:51 UTC  CROP  P03 P03_c02.jpg scan_box=1351,247,1618,349 size=700x267
2026-12-02 07:57:51 UTC  CROP  P05 P05_c01.jpg scan_box=781,877,980,960 size=700x292
2026-12-02 07:57:51 UTC  CROP  P06 P06_c01.jpg scan_box=1505,921,1645,1001 size=700x400
2026-12-02 07:57:52 UTC  CROP  P08 P08_c01.jpg scan_box=626,1407,865,1505 size=700x287
2026-12-02 07:57:52 UTC  CROP  P10 P10_c01.jpg scan_box=891,1578,1504,1714 size=700x155
2026-12-02 07:57:52 UTC  CROP  P11 P11_c01.jpg scan_box=350,1963,569,2066 size=700x329
2026-12-02 07:57:52 UTC  CROP  P12 P12_c01.jpg scan_box=288,2101,428,2209 size=700x540
2026-12-02 07:57:52 UTC  CROP  P13 P13_c01.jpg scan_box=821,2036,1435,2173 size=700x156
2026-12-02 07:57:52 UTC  CROP  P14 P14_c01.jpg scan_box=525,2180,814,2283 size=700x249
2026-12-02 07:57:52 UTC  CROP  P14 P14_c02.jpg scan_box=869,2160,1149,2261 size=700x252
2026-12-02 07:57:52 UTC  CROP  P15 P15_c01.jpg scan_box=444,2284,643,2344 size=700x211
2026-12-02 07:57:53 UTC  CROP  P16 P16_c01.jpg scan_box=1327,2211,1590,2297 size=700x229
2026-12-02 07:57:53 UTC  CROP  P17 P17_c01.jpg scan_box=28,1759,262,1953 size=700x580
2026-12-02 07:58:55 UTC  READINGS  places=14 letters=28 seen_sha256=35be19cfa517d4521221e9fa5c67a5f5146194bcc8d1cd30659156aefc1be1f4
2026-12-02 08:00:40 UTC  APPLY  places=14 changed=3 page_sha256=dd16a29f9ae851d23e1e383158a370619cd557b001ad210666320903ae79857d answers_sha256=c881f1e660c526770fbec0764e94094e7dd0331743a90eba2521eda78e18657f unknown_commands=0
2026-12-02 08:00:40 UTC  DONE  all conditions hold
2026-12-02 08:32:30 UTC  DONE  all conditions hold
```
