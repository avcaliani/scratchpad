# CLI

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white)
![Clojure](https://img.shields.io/badge/Clojure-5881D8?logo=clojure&logoColor=white)
![Babashka](https://img.shields.io/badge/Babashka-FFCA28?logo=clojure&logoColor=black)

Compare CLI argument parsing across languages by building spell scripts that accept similar arguments and print them.

| Script | Language | Libs? |
| --- | --- | --- |
| [lumos.py](lumos.py) | Python | [argparse](https://docs.python.org/3/library/argparse.html) |
| [accio.sh](accio.sh) | Bash | No |
| [expelliarmus.clj](expelliarmus.clj) | Clojure | [clojure.tools.cli](https://github.com/clojure/tools.cli#readme) |
| [protego.clj](protego.clj) | Clojure / Babashka | [babashka.cli](https://github.com/babashka/cli#readme) |

> [!NOTE]
> The way to run each script is described in its opening comments.

**Try to use `make`!!**

```bash
make -C cli                # all scripts
make -C cli POWER=5        # all scripts, power 5
make -C cli python POWER=2 # Python only, power 2
```
