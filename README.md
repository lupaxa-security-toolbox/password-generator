<p align="center">
  <a href="https://github.com/lupaxa-security-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/security-toolbox/readme-logo.png" alt="Security Toolbox" />
  </a>
</p>

<h1 align="center">Password Generator</h1>

Password Generator creates a random password with a chosen length and character-class rules.
Every character is drawn with `secrets`. The matching command-line tool can print 1 to 10 passwords
and, with `--score`, the offline strength card from Password Strength Checker.

The PyPI name is `lupaxa-password-generator`. The import path is `lupaxa.password_generator`. The console script is `password-generator`.
`lupaxa` is a namespace package — there is no `lupaxa/__init__.py`.

Public names: `generate_password`, `__version__`, `get_version()`.

## Install

Python 3.11 or newer:

```bash
pip install lupaxa-password-generator
```

The runtime dependency is `lupaxa-password-strength-checker`, so `--score` works after a normal install. A run without `--score` does not import the checker.

From a clone of this repository (editable install):

```bash
make init
make python-install-dev
```

## Library

```python
from lupaxa.password_generator import generate_password

generate_password()
generate_password(8, skip_symbols=True, skip_digits=True, skip_upper_case=True)
generate_password(16, lower=4, upper=4, digits=4, symbols=4)
```

`generate_password` returns one password. Callers who want several passwords call it in a loop.
The default length is 16. There is no maximum length. The library does not score passwords.

Skip flags remove a class from the pool. Enabled classes are not required to appear unless a minimum is set for that class.
`lower`, `upper`, `digits`, and `symbols` are optional minimum counts. `None` means no minimum.
`0` is valid and inserts no forced characters from that class.

`generate_password` raises `ValueError` for bad values and `TypeError` for the wrong types. `bool` is rejected even though it is a subclass of `int`.

## CLI

```bash
password-generator
password-generator --passwords 3
password-generator --length 20 --digits 2 --symbols 2
password-generator --skip-symbols --skip-confusables
password-generator --score
```

Without `--score`, the command prints one password per line.
With `--score`, it prints each password and then the offline text card from Password Strength Checker.
A low score still exits `0`. Policy rejection stays on `password-strength-checker`.

`--help` exits `0`. `--version` prints `get_version()`. Usage and generation errors go to stderr and exit `2`. Success exits `0`.

> **Note:** `--score` is off unless you pass it. Have I Been Pwned is not called.

## Command Line Options

Long flags only. Defaults: `--passwords 1`, `--length 16`, minima unset, skip flags off, `--score` off.

| Option               | Meaning                                                                                         |
| -------------------- | ----------------------------------------------------------------------------------------------- |
| `--help`, `-h`       | Print the command summary and exit.                                                             |
| `--version`          | Print the version and exit.                                                                     |
| `--passwords N`      | How many passwords to generate. `N` is an integer from 1 to 10.                                 |
| `--length N`         | Password length. The default is 16.                                                             |
| `--lower N`          | Minimum number of lower-case letters.                                                           |
| `--upper N`          | Minimum number of upper-case letters.                                                           |
| `--digits N`         | Minimum number of digits.                                                                       |
| `--symbols N`        | Minimum number of symbols.                                                                      |
| `--skip-lower-case`  | Omit lower-case letters.                                                                        |
| `--skip-upper-case`  | Omit upper-case letters.                                                                        |
| `--skip-digits`      | Omit digits.                                                                                    |
| `--skip-symbols`     | Omit symbols.                                                                                   |
| `--skip-confusables` | Omit lookalike characters from every remaining class. See Character Sets.                       |
| `--skip-url-unsafe`  | Omit URL-unsafe symbols from the symbol class. See Character Sets.                              |
| `--score`            | Print the offline password-strength-checker card after each password. Off unless you pass this. |

## Character Sets

Default classes:

- lower: `a`–`z`
- upper: `A`–`Z`
- digits: `0`–`9`
- symbols: `string.punctuation`

```text
!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
```

The default alphabet has no space and no `£`.

`skip_confusables` removes these characters from every remaining class:

```text
confusable: $ S s 5 B b 8 | I i o 0 1 l O !
```

`skip_url_unsafe` removes these characters from the symbol class:

```text
url-unsafe: $ & + , / : ; = ? @ < > # % { } | ^ ~ [ ] \ " `
```

Filtering runs after the skip flags. If filtering empties the whole pool, generation raises `ValueError`.

## Minima

When any minimum is set, the generator draws that many characters from each class that has a minimum,
fills the remaining length from the full remaining pool, and shuffles the combined characters.

Unset minima count as `0` in the combined total. The sum of `lower`, `upper`, `digits`, and `symbols` must be less than or equal to `length`.

Examples for length 16:

- `digits=4, symbols=2` is valid
- `lower=4, upper=4, digits=4, symbols=4` is valid
- `lower=8, upper=8, digits=1` raises `ValueError`

## Development

```bash
make init
make python-check
```

`make init` checks out the makefile skills. `make python-check` runs Ruff, mypy, and pytest.

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
