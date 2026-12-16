.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara297 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara297 demo

grafico:
	./bin/ara297 grafico assets/grafico.svg

serve:
	./bin/ara297 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara297 grafico /tmp/ara297-grafico-check.svg
	diff assets/grafico.svg /tmp/ara297-grafico-check.svg
	./bin/ara297 demo > /dev/null
	./bin/ara297 analisar exemplo/experimentos.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
