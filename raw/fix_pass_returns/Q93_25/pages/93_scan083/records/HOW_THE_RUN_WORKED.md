# How the run worked: Q93_25_93_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_25_93_083

Page: cote 93, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:52:45 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-02 08:53:10 UTC  CROP  P01 P01_c01.jpg scan_box=468,201,654,281 size=700x301 on=G02
2026-12-02 08:53:10 UTC  CROP  P02 P02_c01.jpg scan_box=329,302,1019,443 size=700x143
2026-12-02 08:53:10 UTC  CROP  P02 P02_c02.jpg scan_box=247,547,986,683 size=700x129
2026-12-02 08:53:10 UTC  CROP  P02 P02_c03.jpg scan_box=400,1023,1080,1243 size=700x226 on=G03
2026-12-02 08:53:10 UTC  CROP  P03 P03_c01.jpg scan_box=772,757,1462,878 size=700x123 on=G02
2026-12-02 08:53:10 UTC  CROP  P03 P03_c02.jpg scan_box=1378,400,1505,538 size=644x700 on=G02
2026-12-02 08:53:10 UTC  CROP  P04 P04_c01.jpg scan_box=1346,1065,2126,1240 size=700x157
2026-12-02 08:53:11 UTC  CROP  P04 P04_c02.jpg scan_box=1324,910,1649,1031 size=700x261
2026-12-02 08:53:11 UTC  CROP  P02 P02_c04.jpg scan_box=293,810,788,954 size=700x204
2026-12-02 08:53:54 UTC  READINGS  places=4 letters=7 seen_sha256=06623be8770704733911fc52489ad4650c5824e8ae4e27e1a61a20e80be914c4
2026-12-02 08:54:57 UTC  APPLY  places=4 changed=2 page_sha256=a78e4fce3dae12235f05731f704c4b270d8170bceaa1097dea37e6f5eb3e4b95 answers_sha256=cc78435fcfeff3b348d3389bfe8427d9e63cd06260f38fdb3d614b397f467fd5 unknown_commands=0
2026-12-02 08:54:57 UTC  DONE  all conditions hold
2026-12-02 09:32:47 UTC  DONE  all conditions hold
```
