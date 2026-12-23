PYTHON ?= python
PIP ?= pip
.PHONY: help install run test lint format
help:
	@echo "install  安装依赖"
	@echo "run      启动开发服务器"
	@echo "test     运行测试"
	@echo "lint     运行 pylint"
	@echo "format   使用 black 格式化"
install:
	$(PIP) install -r requirements.txt
run:
	$(PYTHON) manage.py runserver 0.0.0.0:8000
test:
	$(PYTHON) -m pytest
lint:
	$(PYTHON) -m pylint --load-plugins pylint_django --django-settings-module=finaljobmatch.settings finaljobmatch jobmatch --disable=missing-module-docstring,missing-class-docstring,missing-function-docstring
format:
	$(PYTHON) -m black finaljobmatch jobmatch
