VENV := .venv
VENV_BIN := $(abspath $(VENV))/bin
PYTHON := $(VENV_BIN)/python
VENV_STAMP := $(VENV)/.installed

.DEFAULT_GOAL := run

.PHONY: run
run: $(VENV_STAMP)
	$(PYTHON) runner.py

$(VENV_STAMP): requirements.txt
	python3 -m venv $(VENV)
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -r requirements.txt
	@touch $(VENV_STAMP)

.PHONY: clean
clean:
	rm -rf sim_build results.xml

.PHONY: cleanall
cleanall: clean
	rm -rf $(VENV)
	
.PHONY: wave_clk_same
wave_clk_same: 
	gtkwave ./sim_build/test_same_clock_sequential/dump.fst

.PHONY: wave_clk_diff
wave_clk_diff: 
	gtkwave ./sim_build/test_diff_clock_sequential/dump.fst
