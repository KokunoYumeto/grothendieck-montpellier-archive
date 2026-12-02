# How the run worked: Q91_13_91_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_13_91_099

Page: cote 91, scan 99. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:33:37 UTC  PLACES  places=7 pictures=1 his=0 placed_by_map=6
2026-12-02 09:34:34 UTC  CROP  P01 P01_c01.jpg scan_box=251,22,653,221 size=700x347 on=page.jpg
2026-12-02 09:34:34 UTC  CROP  P01 P01_c02.jpg scan_box=671,28,1217,171 size=700x183
2026-12-02 09:34:34 UTC  CROP  P02 P02_c01.jpg scan_box=705,353,992,442 size=700x217
2026-12-02 09:34:34 UTC  CROP  P03 P03_c01.jpg scan_box=354,430,965,520 size=700x103
2026-12-02 09:34:35 UTC  CROP  P04 P04_c01.jpg scan_box=534,503,1201,588 size=700x89
2026-12-02 09:34:35 UTC  CROP  P05 P05_c01.jpg scan_box=1226,491,1484,581 size=700x244
2026-12-02 09:34:35 UTC  CROP  P06 P06_c01.jpg scan_box=661,579,874,680 size=700x332
2026-12-02 09:34:35 UTC  CROP  P08 P08_c01.jpg scan_box=322,354,439,509 size=528x700 on=G01
2026-12-02 09:36:05 UTC  READINGS  places=7 letters=10 seen_sha256=dab33912b3b0a3acdb9445ed81674121bc7999a59a1a0176b064ed9b05d91d42
2026-12-02 09:36:26 UTC  CROP  P08 P08_c02.jpg scan_box=1374,1893,1611,2119 size=700x668 on=page.jpg
2026-12-02 09:38:40 UTC  APPLY  places=7 changed=6 page_sha256=79f4a5e135d9273e8e671ef084249b6f7822ddb75fdf0d11d37bfc92ed3bd4fa answers_sha256=827a072aeb2ea991b33ee5ebe4923e063f399563238fbed144945cfeaeca0bda unknown_commands=0
2026-12-02 09:38:40 UTC  DONE  all conditions hold
2026-12-02 09:40:28 UTC  DONE  all conditions hold
```
