# Evidence of q-35acwk

- **record of** what happened

## As it stood before the form — 2026-10-10

Found 2026-10-10 by a `/maintain` pass over the edge mechanism: the hosts record promises that the
hook exits clean whatever its input, so it never fails the host, and marks it **⚠ unguarded** — no
test asserts the exit status of `hook.sh` or `questions.py --hook`. The neighbouring promise, that
unreadable input becomes a line of context, has its test in `test_questions.py`; a hook that began
exiting non-zero on some input would pass every test and show only as an error, or a refused
message, in the host. When a test holds it, the record's mark becomes its *validated by*.
