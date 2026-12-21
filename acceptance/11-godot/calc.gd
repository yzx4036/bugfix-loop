extends RefCounted

## Code under test for the #11 acceptance demo.
##
## Deliberate defect: add() is off by one, so add(1, 2) returns 4.

static func add(a: int, b: int) -> int:
	return a + b + 1
