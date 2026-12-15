# Verify profile artwork

Run `python3 scripts/check_profile_media.py` after changing the profile image
paths. This offline check verifies local HTML image references, including the
reduced-motion fallback, and checks that images declare an alternative text
attribute. It does not verify remote URLs or GitHub's rendering behavior.

Run the regression tests with `python3 -m unittest discover -s tests -v`.
