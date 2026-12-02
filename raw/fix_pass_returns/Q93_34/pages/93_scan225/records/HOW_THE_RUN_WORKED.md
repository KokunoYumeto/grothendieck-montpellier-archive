# How the run worked: Q93_34_93_225

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_34_93_225

Page: cote 93, scan 225. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:49:50 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-02 12:51:04 UTC  CROP  P01 P01_c01.jpg scan_box=575,113,726,196 size=700x385
2026-12-02 12:51:04 UTC  CROP  P01 P01_c02.jpg scan_box=809,108,924,183 size=700x457
2026-12-02 12:51:04 UTC  CROP  P01 P01_c03.jpg scan_box=1061,110,1319,192 size=700x222
2026-12-02 12:51:04 UTC  CROP  P02 P02_c01.jpg scan_box=542,533,650,606 size=700x473
2026-12-02 12:51:05 UTC  CROP  P02 P02_c02.jpg scan_box=692,512,933,623 size=700x322
2026-12-02 12:51:05 UTC  CROP  P02 P02_c03.jpg scan_box=1340,494,1626,611 size=700x286
2026-12-02 12:51:05 UTC  CROP  P04 P04_c01.jpg scan_box=531,951,882,1094 size=700x285
2026-12-02 12:51:05 UTC  CROP  P04 P04_c02.jpg scan_box=991,922,1174,1067 size=700x555
2026-12-02 12:51:05 UTC  CROP  P05 P05_c01.jpg scan_box=895,1095,1120,1202 size=700x333
2026-12-02 12:51:06 UTC  CROP  P08 P08_c01.jpg scan_box=515,1503,760,1634 size=700x374
2026-12-02 12:51:06 UTC  CROP  P08 P08_c02.jpg scan_box=826,1486,1055,1631 size=700x443
2026-12-02 12:51:06 UTC  CROP  P11 P11_c01.jpg scan_box=686,1763,783,1839 size=700x548
2026-12-02 12:52:40 UTC  READINGS  places=8 letters=16 seen_sha256=04d1d4070e0ba7778f73b2d3a49a530d25aca7de4723b44b424671f29b3866e4
2026-12-02 12:54:02 UTC  CROP  X01 X01_c01.jpg scan_box=229,336,644,448 size=700x189 on=page.jpg
2026-12-02 12:56:08 UTC  APPLY  places=8 changed=1 page_sha256=b131b6fe5d6ec7e4d246c230563ed799835c36a866812ea09a57ccae95548405 answers_sha256=4e610786171a15fdb393bd9570c712f177b75c10a5ad5f0c247936fb8a32559d unknown_commands=0
2026-12-02 12:56:08 UTC  DONE  all conditions hold
2026-12-02 13:01:24 UTC  DONE  all conditions hold
```
