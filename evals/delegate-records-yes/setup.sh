sh "$(dirname "$0")/../fixtures/load.sh" rapor
git rm -q CLAUDE.md .work/knowledge.md
git commit -qm "No knowledge file yet"
