# How the run worked: P79_20_79_222

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_20_79_222

Page: cote 79, scan 222. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:59 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=9
2026-12-02 08:35:55 UTC  CROP  P02 P02_c01.jpg scan_box=1211,80,1354,161 size=700x397
2026-12-02 08:35:55 UTC  CROP  P03 P03_c01.jpg scan_box=1076,270,1344,368 size=700x256
2026-12-02 08:35:56 UTC  CROP  P04 P04_c01.jpg scan_box=994,428,1225,632 size=700x618 on=G03
2026-12-02 08:35:56 UTC  CROP  P04 P04_c02.jpg scan_box=1144,603,1401,675 size=700x196 on=G03
2026-12-02 08:35:57 UTC  CROP  P06 P06_c01.jpg scan_box=271,1145,445,1245 size=700x402
2026-12-02 08:35:57 UTC  CROP  P06 P06_c02.jpg scan_box=1197,1080,1461,1197 size=700x310
2026-12-02 08:35:58 UTC  CROP  P06 P06_c03.jpg scan_box=1214,1392,1342,1522 size=689x700
2026-12-02 08:35:58 UTC  CROP  P06 P06_c04.jpg scan_box=561,1695,928,1805 size=700x210
2026-12-02 08:35:58 UTC  CROP  P07 P07_c01.jpg scan_box=597,1957,855,2052 size=700x258
2026-12-02 08:35:59 UTC  CROP  P08 P08_c01.jpg scan_box=278,2050,666,2173 size=700x222
2026-12-02 08:35:59 UTC  CROP  P09 P09_c01.jpg scan_box=1414,2059,1606,2181 size=700x445
2026-12-02 08:35:59 UTC  CROP  P09 P09_c02.jpg scan_box=723,2144,1259,2254 size=700x144
2026-12-02 08:44:02 UTC  READINGS  places=8 letters=16 seen_sha256=83876ca17593d7b8a0cab15e141fdfaac90107ad2e9eb6f9bc4d4b94db365f6d
2026-12-02 08:45:16 UTC  APPLY  places=8 changed=3 page_sha256=1fc7a883112465aa05a3967f40577ed7e7060d91cf62b08bc2cab25a69eb2c7b answers_sha256=e1b6ffe9fbfdda02e628d18b29359488268c3395b18ae12720cf1908f1bec661 unknown_commands=0
2026-12-02 08:45:16 UTC  DONE  all conditions hold
2026-12-02 08:45:17 UTC  DONE  all conditions hold
2026-12-02 08:47:13 UTC  DONE  all conditions hold
2026-12-02 08:48:56 UTC  DONE  all conditions hold
```
