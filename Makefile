# Короткі команди для роботи з курсом.
#
#   make md-to-txt
#   make md-to-txt MD_TO_TXT_ARGS="--out text"
#   make md-to-txt MD_TO_TXT_ARGS="--dry-run --verbose"
#
# За замовчуванням скрипт створює .txt поруч із кожним .md.

PYTHON ?= python3

.PHONY: md-to-txt
md-to-txt:
	$(PYTHON) tools/md_to_txt.py $(MD_TO_TXT_ARGS)
