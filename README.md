# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/yudhisutawan77/makefun-captcha-20261208/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/yudhisutawan77/makefun-captcha-20261208/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on [make.fun](https://make.fun).

## The line

> You clicked 'I'm not a robot' in 0.3 seconds — faster than every robot I've ever tested. Congratulations: you're the most human robot I've met.

143 characters. One line, spoken by the CAPTCHA itself: suspicious, a little
powerful, fake-polite — and it turns the test around on the human.

## How it works

`main.py` (Python standard library only) writes the line to the entry
output, resolving the destination in this order: `ENTRY_OUT` (file or
directory), `MAKEFUN_OUTPUT_DIR`, `/output/entry.txt`, then the current
working directory as a last resort.

Run it:

```sh
python3 main.py
```
