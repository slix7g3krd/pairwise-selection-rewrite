import pytest
import ai.rewrite as mod

CASES = [
    ("rwt_range_check", (1,)),
    ("rwt_caret_offset", (1,)),
    ("rwt_latest_selection", (1,)),
    ("rwt_undo_layer", (1,)),
    ("rwt_restore_on_fail", (1,)),
    ("rwt_snapshot", (1,)),
    ("load_rewrite", (1,)),
    ("build_rewrite", (1,)),
    ("render_rewrite", (1,)),
    ("validate_rewrite", (1,)),
    ("metrics_rewrite", (1,)),
    ("audit_rewrite", (1,)),
    ("fallback_rewrite", (1,)),
    ("determinism_rewrite", (1,)),
    ("replay_rewrite", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
