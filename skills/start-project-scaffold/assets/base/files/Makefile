# Verbose switch

ifeq ($(verbose), 1)
$(info Notice: verbose mode requested.)
	compose-flags+=--verbose
endif

# Variables

compose-flags+=--progress plain
# [env-files]

infra-dir = ./infra
stack-yml = $(infra-dir)/docker-compose.yaml
run-compose = docker compose $(compose-flags) -f $(stack-yml)

# Include aliases

-include $(infra-dir)/aliases.mk

# Commands

.PHONY: help-usage help build build/no-cache up down stop down/remove-volumes down/clean-all down/clean-remove-volumes

default: help-usage

help-usage:
	@echo "usage: make <command> [verbose=1]"

help: help-usage

build:
	$(run-compose) build

build/no-cache:
	$(run-compose) build --no-cache

up:
	$(run-compose) up

down:
	$(run-compose) down

stop:
	$(run-compose) stop

down/remove-volumes:
	$(run-compose) down -v

down/clean-all:
	$(run-compose) down --rmi all

down/clean-remove-volumes:
	$(run-compose) down -v --rmi all

# [targets]
