"""pytest plugin: record (and do NOT send) os.getpgid/os.killpg calls made while the repo's tests run."""
import os, signal
CALLS = []
_real_getpgid = os.getpgid
def _getpgid(pid):
    CALLS.append(("getpgid", pid))
    return 424242          # fake group id; nothing real is looked up
def _killpg(pgid, sig):
    CALLS.append(("killpg", pgid, signal.Signals(sig).name))
def pytest_configure(config):
    os.getpgid = _getpgid
    os.killpg = _killpg
def pytest_unconfigure(config):
    print("\nKILLREC calls made by the test:", CALLS)
