# How the run worked: Q19_16_19_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_16_19_091

Page: cote 19, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 11:58:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:05 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=17
2026-12-02 11:40:01 UTC  CROP  P01 P01_c01.jpg scan_box=458,76,669,143 size=700x222
2026-12-02 11:40:01 UTC  CROP  P04 P04_c01.jpg scan_box=737,245,919,330 size=700x327
2026-12-02 11:40:01 UTC  CROP  P05 P05_c01.jpg scan_box=1057,242,1167,351 size=700x694
2026-12-02 11:40:02 UTC  CROP  P07 P07_c01.jpg scan_box=1173,439,1271,508 size=700x493
2026-12-02 11:40:02 UTC  CROP  P08 P08_c01.jpg scan_box=1306,440,1566,524 size=700x226
2026-12-02 11:40:03 UTC  CROP  P10 P10_c01.jpg scan_box=1060,539,1201,637 size=700x487
2026-12-02 11:40:43 UTC  CROP  P16 P16_c01.jpg scan_box=471,802,586,913 size=700x676 on=page.jpg
2026-12-02 11:40:43 UTC  CROP  X01 X01_c01.jpg scan_box=1333,623,1612,744 size=700x304 on=G02
2026-12-02 11:41:42 UTC  CROP  P16 P16_c02.jpg scan_box=418,707,628,901 size=700x647 on=page.jpg
2026-12-02 11:42:03 UTC  READINGS  places=7 letters=14 seen_sha256=b702e20614b85e99c04dd6e94204691015223074863b2bf0d7b7da3dad1ce145
2026-12-02 11:43:25 UTC  APPLY  places=7 changed=3 page_sha256=4198da8e2d6e64cc3b93dba8862fc94a2df8857677776b4fcc69a9bbcb03009f answers_sha256=992a1c8b0e97ade1612545c8e84afddadd95cd6634a13edbfe17391b67c238ce unknown_commands=0
2026-12-02 11:43:25 UTC  DONE  all conditions hold
2026-12-02 11:58:40 UTC  DONE  all conditions hold
```
