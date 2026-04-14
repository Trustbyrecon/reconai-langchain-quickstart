.PHONY: install examples bootstrap

install:
	pip install -r requirements.txt

examples:
	@bash scripts/run_all_examples.sh

bootstrap:
	bash scripts/bootstrap.sh
