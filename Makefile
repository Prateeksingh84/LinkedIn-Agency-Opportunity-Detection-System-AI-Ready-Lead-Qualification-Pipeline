install:
	pip install -r requirements.txt

run:
	python src/main.py

run-csv:
	python src/main.py --input data/simulated_posts.csv

test:
	pytest -v

clean:
	rm -rf outputs/*.csv outputs/*.json .pytest_cache __pycache__
