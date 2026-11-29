# Copyright (c) 2026 FLEXT Team. All rights reserved.
# SPDX-License-Identifier: MIT

_custom-tests:
	+@status=0; \
	$(SELF_MAKE) _builtin-tests || status=$$?; \
	$(SELF_MAKE) _builtin-tests-full || { \
		qualification_status=$$?; \
		[ "$$status" -ne 0 ] || status=$$qualification_status; \
	}; \
	exit "$$status"
