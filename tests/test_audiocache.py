import pytest
import mobile.audiocache as mod

CASES = [
    ("oac_offline_index", (1,)),
    ("oac_content_id", (1,)),
    ("oac_cleanup_playing", (1,)),
    ("oac_duration_probe", (1,)),
    ("oac_account_isolate", (1,)),
    ("oac_local_first", (1,)),
    ("load_audiocache", (1,)),
    ("build_audiocache", (1,)),
    ("render_audiocache", (1,)),
    ("validate_audiocache", (1,)),
    ("metrics_audiocache", (1,)),
    ("audit_audiocache", (1,)),
    ("fallback_audiocache", (1,)),
    ("determinism_audiocache", (1,)),
    ("replay_audiocache", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
