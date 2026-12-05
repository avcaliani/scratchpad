# Spellbook! This Makefile runs the spell scripts across languages.
# Usage 👇
#   make -C cli
#   make -C cli python POWER=5

# Configs & Variables ------------------------------------------------------

.DEFAULT_GOAL := all
.PHONY: all python bash clojure babashka

POWER ?= 3

# Commands ----------------------------------------------------------------

all: python bash clojure babashka

python:
	@printf '\n\033[33m~~ 🐍 Lumos ~~~~~~~~~~~~~~~~~~\033[0m\n'
	python3 lumos.py "wand" \
		--power "$(POWER)" \
		--verbose \
		--effects "sparks,smoke,echo"

bash:
	@printf '\n\033[32m~~ 🐚 Accio ~~~~~~~~~~~~~~~~~~\033[0m\n'
	bash accio.sh "broom" --power "$(POWER)" --verbose

clojure:
	@printf '\n\033[34m~~ λ Expelliarmus ~~~~~~~~~~~~\033[0m\n'
	clojure -M expelliarmus.clj "Draco" \
		--power "$(POWER)" \
		--verbose \
		--effects "sparks,smoke,echo"

babashka:
	@printf '\n\033[31m~~ 🪆 Protego ~~~~~~~~~~~~~~~~\033[0m\n'
	bb protego.clj "caster" \
		--power "$(POWER)" \
		--verbose \
		--effects "sparks,smoke,echo"
