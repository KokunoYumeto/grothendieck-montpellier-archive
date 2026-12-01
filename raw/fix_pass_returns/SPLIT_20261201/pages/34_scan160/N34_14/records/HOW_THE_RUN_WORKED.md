# How the run worked: N34_14_34_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_14_34_160

Page: cote 34, scan 160. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:51:23 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=3
2026-12-01 17:51:57 UTC  CROP  P06 P06_c01.jpg scan_box=233,419,545,646 size=700x509
2026-12-01 17:51:57 UTC  CROP  P07 P07_c01.jpg scan_box=735,418,1357,501 size=700x93
2026-12-01 17:51:57 UTC  CROP  P07 P07_c02.jpg scan_box=962,502,1396,663 size=700x260
2026-12-01 17:51:58 UTC  CROP  P07 P07_c03.jpg scan_box=1413,665,1675,772 size=700x286
2026-12-01 17:51:58 UTC  CROP  P08 P08_c01.jpg scan_box=372,843,618,934 size=700x259
2026-12-01 17:51:58 UTC  CROP  P08 P08_c02.jpg scan_box=661,817,1042,908 size=700x167
2026-12-01 17:51:59 UTC  CROP  P08 P08_c03.jpg scan_box=674,907,1036,1051 size=700x278
2026-12-01 17:51:59 UTC  CROP  P08 P08_c04.jpg scan_box=700,1029,1134,1135 size=700x171
2026-12-01 17:52:32 UTC  READINGS  places=3 letters=6 seen_sha256=7da9267f5ad50304df0fd631f7feb250a57c5634882401cd73d52837ae8f63c9
2026-12-01 17:53:44 UTC  APPLY  places=3 changed=3 page_sha256=830fba6a6ed27ca88b2918e65081e31acdf29e2b4ec4b3c1a1503ab573671204 answers_sha256=8b904fee5b3ac9bca9a1fef885d2e57ccc0597920cfbd900b0bffd36e2b5f7e1 unknown_commands=0
2026-12-01 17:53:44 UTC  DONE  all conditions hold
2026-12-01 18:06:57 UTC  DONE  all conditions hold
2026-12-01 18:08:25 UTC  DONE  all conditions hold
```
