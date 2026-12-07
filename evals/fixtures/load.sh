# Copies a fixture project into the eval workspace as a git repository with one commit.
set -e
cp -R "$(dirname "$0")/$1/." .
git init -q
git config user.name eval
git config user.email eval@example.invalid
git add -A
git commit -qm "Work so far"
