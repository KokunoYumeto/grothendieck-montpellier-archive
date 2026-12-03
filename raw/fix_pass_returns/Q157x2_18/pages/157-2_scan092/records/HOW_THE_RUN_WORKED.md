# How the run worked: Q157x2_18_157-2_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_18_157-2_092

Page: cote 157-2, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:53 UTC  PLACES  places=5 pictures=7 his=0 placed_by_map=10
2026-12-03 20:44:04 UTC  CROP  P01 P01_c01.jpg scan_box=1173,62,1403,157 size=700x289
2026-12-03 20:44:04 UTC  CROP  P02 P02_c01.jpg scan_box=438,239,589,332 size=700x431
2026-12-03 20:44:04 UTC  CROP  P05 P05_c01.jpg scan_box=633,1076,1091,1202 size=700x193
2026-12-03 20:44:04 UTC  CROP  P05 P05_c02.jpg scan_box=1070,1049,1401,1201 size=700x321
2026-12-03 20:44:04 UTC  CROP  P05 P05_c03.jpg scan_box=719,1217,1149,1444 size=700x370
2026-12-03 20:44:04 UTC  CROP  P05 P05_c04.jpg scan_box=1184,1166,1468,1369 size=700x500
2026-12-03 20:44:04 UTC  CROP  P07 P07_c01.jpg scan_box=1280,1622,1616,1771 size=700x310
2026-12-03 20:44:04 UTC  CROP  P08 P08_c01.jpg scan_box=699,1771,1079,1877 size=700x195
2026-12-03 20:44:21 UTC  READINGS  places=5 letters=5 seen_sha256=7b13730ca3bc3a6e1602db1108234bfe6bca14149e6d7ebed9c9c81075f6e2cf
2026-12-03 20:44:29 UTC  CROP  X01 X01_c01.jpg scan_box=1349,2099,1607,2191 size=700x250 on=G07
2026-12-03 20:44:29 UTC  CROP  X02 X02_c01.jpg scan_box=1099,1634,1328,1775 size=700x431 on=G06
2026-12-03 20:45:03 UTC  APPLY  places=5 changed=5 page_sha256=277e78212e62336c38a0bfd298dd3ba0046a5689459f60a60ab52f05552c6d0a answers_sha256=554bb9a710c10a22a21f6dbb7d408bce99b74dfb9881c719788fcc69dfd71971 unknown_commands=0
2026-12-03 20:45:03 UTC  DONE  all conditions hold
2026-12-03 20:45:38 UTC  DONE  all conditions hold
```
