easy:
ifndef ARG
	python3 npuzzle-gen.py 3 > map.txt && make --no-print-directory run ARG="map.txt"
endif
	python3 npuzzle-gen.py $(ARG) > map.txt && make --no-print-directory run ARG="map.txt"

run:
ifndef ARG
	@echo "Error: ARG is required. Usage: make run ARG=map.txt"; exit 1
endif
	@python3 main.py $(ARG)

rerun:
	@python3 main.py "map.txt"

clean:
	rm -rf ./__pycache__

all: easy
.PHONY: run clean
