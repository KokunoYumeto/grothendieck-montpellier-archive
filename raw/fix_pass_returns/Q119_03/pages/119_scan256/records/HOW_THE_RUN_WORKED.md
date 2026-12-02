# How the run worked: Q119_03_119_256

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_03_119_256

Page: cote 119, scan 256. Written by tools/done.py from out/progress.log, 2026-12-02 19:45:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 7 |

| decided by | places |
|---|---|
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:34:22 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=7
2026-12-02 19:34:51 UTC  CROP  P04 P04_c01.jpg scan_box=1399,1182,1588,1231 size=700x181
2026-12-02 19:34:52 UTC  CROP  P04 P04_c02.jpg scan_box=270,1235,432,1288 size=700x229
2026-12-02 19:34:52 UTC  CROP  P06 P06_c01.jpg scan_box=1369,1746,1535,1799 size=700x223
2026-12-02 19:35:19 UTC  READINGS  places=7 letters=14 seen_sha256=00f9e59dae0c715cd4fee4bf5dd409fa84398eaccf341a1b84316bb60fd3f9fb
2026-12-02 19:36:17 UTC  APPLY  places=7 changed=0 page_sha256=f69fad9ceacc341d8eeaa9f261cbaaddc1f828ff64fb0e8facc1f27c4851d320 answers_sha256=86191d08b4a494fad0325e618ac0bce0dde910c2140eddf2f4ca436e94af2b42 unknown_commands=0
2026-12-02 19:36:17 UTC  DONE  all conditions hold
2026-12-02 19:45:16 UTC  DONE  all conditions hold
```
