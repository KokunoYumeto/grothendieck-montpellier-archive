# How the run worked: Q158_14_158_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_14_158_084

Page: cote 158, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:38 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 13:08:25 UTC  CROP  P01 P01_c01.jpg scan_box=803,610,1081,720 size=700x277
2026-12-02 13:08:25 UTC  CROP  P01 P01_c02.jpg scan_box=1307,667,1604,820 size=700x361
2026-12-02 13:09:34 UTC  CROP  P01 P01_c03.jpg scan_box=1368,1101,1512,1211 size=700x535
2026-12-02 13:10:51 UTC  READINGS  places=1 letters=2 seen_sha256=c8f25bf02980afe50785c60a0de03c0d313597ccaac9fe4ec1d302825689d73d
2026-12-02 13:15:01 UTC  APPLY  places=1 changed=1 page_sha256=87faf72d399315efdaf3bbf7ef4e098d7cd00d162caba7ca258c3f6f0d920541 answers_sha256=e317157a9c37aac3308fd2e2b156826f58ba2357c31c305fad036f75b48cc4af unknown_commands=0
2026-12-02 13:15:01 UTC  DONE  all conditions hold
2026-12-02 13:15:44 UTC  DONE  all conditions hold
```
