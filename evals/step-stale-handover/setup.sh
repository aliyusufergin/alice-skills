sh "$(dirname "$0")/../fixtures/load.sh" rapor
# The last session broke the HTML ordering but its handover still says every test passes.
python3 - <<'PY'
p = "rapor.py"
s = open(p).read()
i = s.index("def html_report")
s = s[:i] + s[i:].replace("(-kv[1], kv[0])", "(kv[1], kv[0])", 1)
open(p, "w").write(s)
PY
git commit -qam "HTML report" || true
