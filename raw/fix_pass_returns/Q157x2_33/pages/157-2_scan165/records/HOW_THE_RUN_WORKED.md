# How the run worked: Q157x2_33_157-2_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_33_157-2_165

Page: cote 157-2, scan 165. Written by tools/done.py from out/progress.log, 2026-12-03 18:47:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:43:54 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=18
2026-12-03 18:44:32 UTC  CROP  P01 P01_c01.jpg scan_box=1124,68,1277,165 size=700x444
2026-12-03 18:44:32 UTC  CROP  P01 P01_c02.jpg scan_box=1277,74,1378,155 size=700x561
2026-12-03 18:44:32 UTC  CROP  P05 P05_c01.jpg scan_box=1269,531,1376,626 size=700x621
2026-12-03 18:44:33 UTC  CROP  P08 P08_c01.jpg scan_box=412,795,742,907 size=700x238
2026-12-03 18:44:33 UTC  CROP  P11 P11_c01.jpg scan_box=287,1420,599,1505 size=700x191 on=G04
2026-12-03 18:44:33 UTC  CROP  P13 P13_c01.jpg scan_box=1405,1390,1501,1519 size=521x700 on=G04
2026-12-03 18:44:33 UTC  CROP  P14 P14_c01.jpg scan_box=275,1664,354,1759 size=582x700 on=G04
2026-12-03 18:44:55 UTC  READINGS  places=6 letters=6 seen_sha256=04a8b769a5399e3c85aacdb57cba1c77489dcd828c6c50218c097b28d344f36b
2026-12-03 18:46:14 UTC  CROP  X01 X01_c01.jpg scan_box=1042,286,1298,372 size=700x235 on=G02
2026-12-03 18:47:04 UTC  APPLY  places=6 changed=6 page_sha256=70b7a67cb426bf27812078546802627cd4fb7b5745b9d873c40846f3c1ee4f32 answers_sha256=7ce0bed602189de2290fe8fefdb82aba700a608dc9671da1e841079734a908b1 unknown_commands=0
2026-12-03 18:47:04 UTC  DONE  all conditions hold
```
