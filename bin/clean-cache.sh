cd `dirname $0`/..

find . -type d -name '__pycache__' -prune -exec rm -rf '{}' +
rm -fr .mypy_cache .pytetst_cache .ruff_cache
