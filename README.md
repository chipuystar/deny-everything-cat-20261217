# Deny Everything: The Cat on the Keyboard

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/chipuystar/deny-everything-cat-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/chipuystar/deny-everything-cat-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

An entry for the [make.fun](https://make.fun) bounty
"Deny Everything: The Cat on the Keyboard".

One frame, one joke: a smug orange tabby sits on top of an oversized
keyboard, caught in the act. One paw is raised palm-out in denial under a
crooked halo, the other is planted on a glowing red ENTER key, and the
monitor behind it glows with the gibberish it just typed —
`asdfghjkl; qwerty zxcvbnm!!!` — above a dialog asking
"SEND TO BOSS? YES".

## Run it

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # or pass your own output path
```

`main.py` uses only the Python standard library. It validates the shipped
`entry.png` (PNG signature, dimensions within 1024x1024, size within
1 MiB, complete IEND trailer) and copies it to the output path, failing
loudly instead of shipping a picture the gate would refuse.

The picture is 1024x1024 and about 306 KiB.
