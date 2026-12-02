# How the run worked: Q100_02_100_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_02_100_006

Page: cote 100, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:29 UTC  PLACES  places=3 pictures=6 his=0 placed_by_map=19
2026-12-02 12:34:03 UTC  CROP  P20 P20_c01.jpg scan_box=393,497,733,599 size=700x210 on=G01
2026-12-02 12:34:03 UTC  CROP  P22 P22_c01.jpg scan_box=22,1440,409,1809 size=700x667
2026-12-02 12:34:04 UTC  CROP  P22 P22_c02.jpg scan_box=228,1692,916,2188 size=700x505 on=page.jpg
2026-12-02 12:34:04 UTC  CROP  P23 P23_c01.jpg scan_box=1187,1948,1710,2200 size=700x337 on=page.jpg
2026-12-02 12:35:05 UTC  READINGS  places=3 letters=5 seen_sha256=cb959ac4e6657595160302379c07f1ac2135f2e97b56c008780acb9a4a52c2bf
2026-12-02 12:35:57 UTC  CROP  P20 P20_c02.jpg scan_box=1099,1970,1587,2181 size=700x303 on=G05
2026-12-02 12:37:46 UTC  APPLY  places=3 changed=2 page_sha256=40190c6f9adf223f27f4946850296614936752f9af24404440b3515f1083b2f4 answers_sha256=15778201ae4a50f16f2f4ac9e05306fca5c497b004903a30aede26fbdf3c8d5d unknown_commands=0
2026-12-02 12:37:46 UTC  DONE  all conditions hold
2026-12-02 12:51:00 UTC  DONE  all conditions hold
```
