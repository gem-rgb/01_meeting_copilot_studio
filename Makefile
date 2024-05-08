WEB_DIR := apps/web
API_DIR := services/api
WORKER_DIR := services/audio-worker

.PHONY: check web-build api-test worker-test

check: web-build api-test worker-test

web-build:
	cd $(WEB_DIR) && npm run build

api-test:
	cd $(API_DIR) && python -m unittest discover -s tests

worker-test:
	cd $(WORKER_DIR) && cargo test
