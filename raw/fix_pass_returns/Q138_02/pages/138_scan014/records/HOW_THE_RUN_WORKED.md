# How the run worked: Q138_02_138_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_02_138_014

Page: cote 138, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:21:05 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=4
2026-12-02 13:21:39 UTC  CROP  P04 P04_c01.jpg scan_box=590,361,837,473 size=700x317
2026-12-02 13:21:39 UTC  CROP  P04 P04_c02.jpg scan_box=934,383,1303,501 size=700x224
2026-12-02 13:21:56 UTC  READINGS  places=1 letters=2 seen_sha256=23bdaf61030f11fffece74d1de2a915fe6565a5b6657db41e735ff70da599790
2026-12-02 13:22:59 UTC  APPLY  places=1 changed=0 page_sha256=3ac84b6a87e8713226ec1fbd7ce30c0574f7748c113194ddba3f0bfb97f712c3 answers_sha256=89ec7058f740f94c5a68cffbcfbf30cc0a0c87d5794e3fa9456c27b6b2976387 unknown_commands=0
2026-12-02 13:22:59 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  APPLY  places=1 changed=0 page_sha256=3ac84b6a87e8713226ec1fbd7ce30c0574f7748c113194ddba3f0bfb97f712c3 answers_sha256=bf37b199f8945a9919703a5d38d0c51ec360e15ce791f7c2c78d866293e27124 unknown_commands=0
2026-12-02 13:27:37 UTC  DONE  all conditions hold
2026-12-02 13:29:00 UTC  DONE  all conditions hold
```
