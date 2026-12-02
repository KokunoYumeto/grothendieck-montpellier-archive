# How the run worked: Q31_06_31_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_06_31_086

Page: cote 31, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:05 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=3
2026-12-02 12:54:19 UTC  CROP  P01 P01_c01.jpg scan_box=1306,1956,1473,2038 size=700x344 on=G03
2026-12-02 12:54:19 UTC  CROP  P02 P02_c01.jpg scan_box=1141,1800,1269,1891 size=700x498 on=G03
2026-12-02 12:54:19 UTC  CROP  P03 P03_c01.jpg scan_box=561,708,848,809 size=700x246 on=G03
2026-12-02 12:54:19 UTC  CROP  P03 P03_c02.jpg scan_box=259,378,647,451 size=700x132 on=G02
2026-12-02 12:54:20 UTC  CROP  P03 P03_c03.jpg scan_box=1074,226,1333,300 size=700x200 on=G02
2026-12-02 12:54:20 UTC  CROP  P03 P03_c04.jpg scan_box=406,97,494,157 size=700x477 on=G01
2026-12-02 12:56:35 UTC  READINGS  places=3 letters=6 seen_sha256=6ad3a8d028f553a01df48be7e9c012b6127a1a04f1bc8d4c0e556a60875caa03
2026-12-02 13:01:20 UTC  APPLY  places=3 changed=3 page_sha256=22a16a9c5c386f51f20c7b6972ab033ad12a5173810cb5758cdf14a0435b5e47 answers_sha256=7131e1c4717c330e6c6ed955743af19e5037f0eae4d6bb34752aac33df57b8e7 unknown_commands=0
2026-12-02 13:01:20 UTC  DONE  all conditions hold
2026-12-02 13:03:31 UTC  DONE  all conditions hold
```
