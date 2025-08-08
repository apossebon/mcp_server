set -e
 
CONFIG_DIR="configenv"
 
ln -s "$CONFIG_DIR/.vscode" .vscode
ln -s "$CONFIG_DIR/.python-version" .python-version
ln -s "$CONFIG_DIR/pyproject.toml" pyproject.toml
ln -s "$CONFIG_DIR/uv.lock" uv.lock
ln -s "$CONFIG_DIR/README.md" README.md