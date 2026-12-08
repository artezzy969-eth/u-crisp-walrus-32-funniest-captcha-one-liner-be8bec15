# Funniest CAPTCHA One-Liner

Entry for the make.fun bounty "Funniest CAPTCHA One-Liner"
(slug `u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15`).

## The line

> Select all the traffic lights. I knew you were human before you
> started — I just wanted to watch you audition for a checkbox.

The CAPTCHA itself is speaking: fake-polite, faintly smug, and already sure
of the answer. The test was never a test — it was a performance, and the
machine is the only audience that matters.

## How it runs

```sh
python3 main.py
```

`main.py` (Python standard library only, no network) writes the one-liner to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The write
is atomic, the file is mode `0644`, and there is no trailing newline — the
entry is a single line of 1–200 UTF-8 characters, as the bounty gate requires.

## License

MIT — see `LICENSE`.
