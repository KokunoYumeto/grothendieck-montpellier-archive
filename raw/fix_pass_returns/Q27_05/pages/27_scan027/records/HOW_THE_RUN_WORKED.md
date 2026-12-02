# How the run worked: Q27_05_27_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_05_27_027

Page: cote 27, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:22 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=5
2026-12-02 12:31:35 UTC  CROP  P01 P01_c01.jpg scan_box=286,103,594,203 size=700x227
2026-12-02 12:31:35 UTC  CROP  P01 P01_c02.jpg scan_box=813,115,943,212 size=700x522
2026-12-02 12:31:35 UTC  CROP  P02 P02_c01.jpg scan_box=558,217,948,303 size=700x154
2026-12-02 12:31:35 UTC  CROP  P02 P02_c02.jpg scan_box=1216,225,1348,315 size=700x477
2026-12-02 12:31:35 UTC  CROP  P03 P03_c01.jpg scan_box=295,334,491,494 size=700x571
2026-12-02 12:31:35 UTC  CROP  P04 P04_c01.jpg scan_box=598,404,1041,500 size=700x152
2026-12-02 12:31:36 UTC  CROP  P04 P04_c02.jpg scan_box=1275,477,1644,603 size=700x239
2026-12-02 12:31:36 UTC  CROP  P05 P05_c01.jpg scan_box=331,769,618,881 size=700x273
2026-12-02 12:32:31 UTC  READINGS  places=5 letters=10 seen_sha256=86fc64a6778b96905da27df64f148252cf5a866cfcef63826af70c7e8ae4bba4
2026-12-02 12:34:05 UTC  APPLY  places=5 changed=3 page_sha256=67f613ab34e232a8d25bc13bb99cb02dc718f336960dd0a446cc7c8350be0440 answers_sha256=afcc05f59890ed12b085af1eb2fb067982109ad2a95e9bbfb563de0f26b6dc35 unknown_commands=0
2026-12-02 12:34:05 UTC  DONE  all conditions hold
2026-12-02 13:09:00 UTC  DONE  all conditions hold
```
