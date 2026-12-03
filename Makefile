.PHONY: test validate all route-holdout verify-installed install

PLANS = reflective-prompt-library/plans

test:
	python3 -m pytest $(PLANS)/tests/ -v

validate:
	python3 $(PLANS)/validate_links.py
	python3 $(PLANS)/lint_skills.py
	python3 $(PLANS)/validate_governance.py
	python3 $(PLANS)/validate_project_knowledge.py
	python3 $(PLANS)/validate_record_hygiene.py
	python3 $(PLANS)/validate_benchmark_fixture.py
	python3 $(PLANS)/validate_skill_examples.py
	python3 $(PLANS)/validate_route_fixture.py
	python3 $(PLANS)/route_paraphrase_eval.py
	python3 $(PLANS)/route_paraphrase_eval.py $(PLANS)/route-002-holdout-eval.yaml
	python3 $(PLANS)/route_paraphrase_eval.py $(PLANS)/route-003-adversarial-eval.yaml

all: test validate

# Report-only measurements outside `all`: ROUTE-004 is an independent holdout that must never be
# tuned against (its floor is guarded in pytest); verify-installed inspects this machine's host
# skill roots, which CI does not have.
route-holdout:
	-python3 $(PLANS)/route_paraphrase_eval.py $(PLANS)/route-004-independent-holdout-eval.yaml

verify-installed:
	python3 $(PLANS)/verify_installed_skills.py

install: export TEAPROMPT_INSTALL_DEST := $(value DEST)
install: export TEAPROMPT_INSTALL_MODE := $(or $(value MODE),copy)
install:
	./scripts/install-skills.sh --dest "$$TEAPROMPT_INSTALL_DEST" --mode "$$TEAPROMPT_INSTALL_MODE"
