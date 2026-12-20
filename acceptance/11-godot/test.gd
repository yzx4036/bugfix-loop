extends SceneTree

# Headless acceptance script (#11): exits non-zero while the "bug" is present.
# Run with: godot --headless -s test.gd

func _init() -> void:
	var value: int = 1 + 1
	if value != 3:
		push_error("expected 3, got %d" % value)
		quit(1)
		return
	quit(0)
