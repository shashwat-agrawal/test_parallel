#---------------------------------------------------------------------------
# SETUP
#---------------------------------------------------------------------------
PYTHON3               := /usr/bin/env python3
TMPDIR_BASENAME       := TMP
PARALLEL_RUNNER       := $(PYTHON3) $(PWD)/../bin/run_parallel --check_frequency 10 --test_base $(TMPDIR_BASENAME)
UNIT_TESTS_PARALLEL   := $(foreach file, $(shell find unit_tests -name '*.py'), --target $(file)-py)

#---------------------------------------------------------------------------
# FUNCTIONS
#---------------------------------------------------------------------------
define run_with_python
	$(PYTHON3) $1
endef

define run_parallel
	$(PARALLEL_RUNNER) $1
endef

#---------------------------------------------------------------------------
# TARGETS
#---------------------------------------------------------------------------
%-py:
	$(call run_with_python, $*)

unit_tests-parallel:
	$(call run_parallel, $(UNIT_TESTS_PARALLEL))

clean:
	rm -rf $(PWD)/$(TMPDIR_BASENAME)

