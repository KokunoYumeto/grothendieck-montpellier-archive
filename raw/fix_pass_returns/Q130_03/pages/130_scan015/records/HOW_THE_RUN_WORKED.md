# How the run worked: Q130_03_130_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_03_130_015

Page: cote 130, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:16:58 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-02 12:18:05 UTC  CROP  P02 P02_c01.jpg scan_box=1284,163,1559,283 size=700x305
2026-12-02 12:18:05 UTC  CROP  P03 P03_c01.jpg scan_box=293,658,558,736 size=700x206
2026-12-02 12:18:05 UTC  CROP  P04 P04_c01.jpg scan_box=788,610,1134,708 size=700x198
2026-12-02 12:18:05 UTC  CROP  P05 P05_c01.jpg scan_box=614,784,741,833 size=700x270
2026-12-02 12:18:05 UTC  CROP  P06 P06_c01.jpg scan_box=1123,691,1258,809 size=700x612
2026-12-02 12:18:06 UTC  CROP  P11 P11_c01.jpg scan_box=918,1298,1086,1394 size=700x400
2026-12-02 12:18:06 UTC  CROP  P13 P13_c01.jpg scan_box=36,1147,227,1269 size=700x447 on=G04
2026-12-02 12:19:13 UTC  READINGS  places=8 letters=14 seen_sha256=5b6897dbadcdade43f4f62cbb22f25589d7e7bb7fe409eb602142c788e283d8e
2026-12-02 12:19:58 UTC  CROP  P11 P11_c02.jpg scan_box=572,1313,742,1400 size=700x358
2026-12-02 12:21:57 UTC  APPLY  places=8 changed=1 page_sha256=8edecb8b6db1c4ed883f34c2edaab97a3ce94fed4eb726d7cb3e11b0b13a0516 answers_sha256=2866e53f7b2ff380f96ed374a2799df765001eedb889e314d4b76c2606e5be23 unknown_commands=0
2026-12-02 12:21:57 UTC  DONE  all conditions hold
2026-12-02 12:52:11 UTC  DONE  all conditions hold
```
