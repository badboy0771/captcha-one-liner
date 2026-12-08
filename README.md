# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/competitions/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/badboy0771/captcha-one-liner/rank.svg)](https://make.fun/competitions/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/badboy0771/captcha-one-liner/reward.svg)](https://make.fun/competitions/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

One line a CAPTCHA challenge says to a human proving they are not a robot — for the [Funniest CAPTCHA One-Liner](https://make.fun/competitions/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) competition on make.fun.

## The entry

> Please prove you're human by naming the exact song stuck in your head right now. No humming. I will know.

The CAPTCHA demands proof no test could ever verify — naming the song stuck in your head — with fake politeness and a smug little threat at the end. It is an impossible test, and the machine knows it, the human knows the machine knows it, and the machine is enjoying it anyway.

## How it works

`main.py` (Python standard library only, no network) picks the sharpest of three candidate one-liners, validates it against the gate (exactly one line, 1–200 characters, not blank), and writes it to `/output/entry.txt` with no trailing newline, so the file holds exactly the joke.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
