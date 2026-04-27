# Hook: Auto Test on Save

**Trigger**: When a Python source file in `src/` is saved
**Action**: Run `python -m pytest --tb=short -q`
**Purpose**: Catch regressions immediately after editing source code
