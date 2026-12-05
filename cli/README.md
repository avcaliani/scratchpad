# CLI

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white)
![Clojure](https://img.shields.io/badge/Clojure-5881D8?logo=clojure&logoColor=white)
![Babashka](https://img.shields.io/badge/Babashka-FFCA28?logo=clojure&logoColor=black)

## TL;DR;

Compare CLI argument parsing across languages by building spell scripts that accept similar arguments and print them.

| Script | Language | Libs? |
| --- | --- | --- |
| [lumos.py](lumos.py) | Python | [argparse](https://docs.python.org/3/library/argparse.html) |
| [accio.sh](accio.sh) | Bash | No |
| [expelliarmus.clj](expelliarmus.clj) | Clojure | [clojure.tools.cli](https://github.com/clojure/tools.cli#readme) |
| [protego.clj](protego.clj) | Clojure / Babashka | [babashka.cli](https://github.com/babashka/cli#readme) |

> [!NOTE]
> The way to run each script is described in its opening comments.

## Arguments

```bash
target           # positional string, required
-p, --power      # integer, 1 through 5, default 1
-v, --verbose    # boolean, default false
-e, --effects    # comma-separated list, default []
-h, --help       # usage
```
