#!/bin/sh
# Mechanism: mechanism-shape
# Every core hook runs here. A host's hooks are launched by a Git alias, its call before a tool
# with a second argument:
#
#     git -c "alias.gw-hook=!sh .agents/scripts/gw/hook.sh" gw-hook <host>
#     git -c "alias.gw-hook=!sh .agents/scripts/gw/hook.sh" gw-hook <host> before-tool
#     git -c "alias.gw-hook=!sh .agents/scripts/gw/hook.sh" gw-hook <host> before-send
#
# Git is on the path of every shell the hosts were seen to use — Git Bash, Windows PowerShell,
# cmd — and runs an alias under its own sh from the repository's top level, so one command serves
# every host and platform, from whatever folder the host's shell stands in. Git's own `pre-push` is
# launched by the clone's hook file, `sh .agents/scripts/gw/hook.sh pre-push <remote> <url>`, from
# the same top level. The interpreter is the one the link step recorded in this clone's common Git
# directory, a worktree's own record read first: a bare `python` may be the Windows Store stub, and
# `uv` is one machine's habit. What a hook says is run under it by `hook.py`.
#
# The host branches never fail the host, and a refusal is not a failure. Three branches refuse by
# design: `before-tool`, a call that names a file the tree closes to agents, through the harness
# mechanism's script; `before-send`, a message to another session that does not say what its
# sender waits for, through the session mechanism's script; `pre-push`, a push that carries a broken record of the method, which is
# stopped, and the checks say why.

host="$1"

interpreter() {
    # The worktree's own record, then the common directory's, so a session or a push in a linked
    # worktree runs under the clone's interpreter.
    for record in "$(git rev-parse --git-path gw-interpreter 2>/dev/null)" \
                  "$(git rev-parse --git-common-dir 2>/dev/null)/gw-interpreter"; do
        if [ -n "$record" ] && [ -f "$record" ]; then
            found=$(head -n 1 "$record" | tr -d '\r')
            if [ -n "$found" ] && [ -f "$found" ]; then
                printf '%s\n' "$found"
                return 0
            fi
        fi
    done
    return 1
}

recorded() {
    # The clone's record read into `python` with no process started, which `interpreter` costs
    # four of: every message and every tool call waits for a hook. A linked worktree, whose `.git`
    # is a file, and a record that names no file are left to `interpreter`.
    [ -f .git/gw-interpreter ] || return 1
    IFS= read -r python < .git/gw-interpreter || [ -n "$python" ] || return 1
    case "$python" in *[[:cntrl:]]) python=${python%?} ;; esac
    [ -n "$python" ] && [ -f "$python" ]
}

if [ "$2" = "before-tool" ]; then
    # A host calls this before every tool, and is wired to only in a tree that lists files closed
    # to agents; a tree whose list is gone leaves at once. The harness mechanism's script reads the
    # host's payload and decides, and what it prints is the host's own form of a refusal. Where
    # it cannot answer — no interpreter recorded, a fault of its own — every call is refused,
    # since nothing else tells which call names a listed file, and the reason names the step the
    # person runs.
    # TODO q-hqk736: the refusal of every call where the check cannot run is on trial.
    [ -f local.secrets.txt ] || exit 0
    if recorded || python=$(interpreter); then
        if answer=$("$python" .agents/scripts/gw/before_tool.py --hook "$host"); then
            [ -z "$answer" ] || printf '%s\n' "$answer"
            exit 0
        fi
        why="The check of the files this tree closes to agents could not run, so no tool call passes until it is mended: .agents/scripts/gw/before_tool.py failed on this call. Tell the person to run once, in a terminal: python .agents/scripts/gw/harness.py . --check - it says whether this tree's copy of the harness is whole. On Windows, py -3 for python."
    else
        why="The check of the files this tree closes to agents could not run, so no tool call passes: this clone has no interpreter recorded. Tell the person to run once, in a terminal: python .agents/scripts/gw/harness.py . --links - on Windows, py -3 for python, which may be the Store stub."
    fi
    case "$host" in
        claude-code) printf '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "%s"}}\n' "$why" ;;
        *) printf '%s\n' "$why" >&2; exit 2 ;;
    esac
    exit 0
fi

if [ "$2" = "before-send" ]; then
    # A host calls this before a message to another session. The session mechanism's script reads
    # the host's payload and decides, and what it prints is the host's own form of a refusal.
    # Where it cannot answer, the send passes: a message holds no secret, and a check that cannot
    # run would otherwise silence every session.
    if recorded || python=$(interpreter); then
        if answer=$("$python" .agents/scripts/gw/before_send.py --hook "$host"); then
            [ -z "$answer" ] || printf '%s\n' "$answer"
        fi
    fi
    exit 0
fi

if [ "$host" = "pre-push" ]; then
    # Git hands one line per ref: <local ref> <local sha> <remote ref> <remote sha>. No lines is
    # nothing sent; a deletion sends nothing. A push whose paths fall under none of the method's
    # roots starts no interpreter; a listing that fails wakes the checks, since what cannot be
    # listed is checked.
    # TODO q-5jcptm: the roots stand here and in harness.py until each mechanism's
    # table of its records carries them.
    remote="$2"
    refs=$(cat)
    [ -n "$refs" ] || exit 0
    roots='^"?(docs/|\.agents/|AGENTS\.md"?$|CLAUDE\.md"?$|local\.rules\.md"?$)'
    woken=""
    while read -r local_ref local_sha remote_ref remote_sha; do
        case "$local_sha" in *[!0]*) ;; *) continue ;; esac
        case "$remote_sha" in
            *[!0]*) paths=$(git -c core.quotepath=off diff --no-renames --name-only "$remote_sha" "$local_sha" 2>/dev/null) ;;
            *) paths=$(git -c core.quotepath=off log --root --no-renames --diff-merges=first-parent --name-only \
                   --format= "$local_sha" --not "--remotes${remote:+=$remote}" 2>/dev/null) ;;
        esac || { woken=1; break; }
        if printf '%s\n' "$paths" | grep -qE "$roots"; then
            woken=1
            break
        fi
    done <<EOF
$refs
EOF
    [ -n "$woken" ] || exit 0
    if ! python=$(interpreter); then
        printf '%s\n' "pre-push: this clone has no interpreter recorded, so the method's records go unchecked here; run \`python .agents/scripts/gw/harness.py . --links\` once." >&2
        exit 0
    fi
    printf '%s\n' "$refs" | "$python" .agents/scripts/gw/harness.py . --pre-push "$remote"
    exit $?
fi

if recorded || python=$(interpreter); then
    # Every message waits for this branch, and each process it starts is part of the wait, so the
    # shell starts none but the interpreter: the lines the mechanisms add, and the store's hook that
    # prints them, are run by `hook.py` in one.
    exec "$python" .agents/scripts/gw/hook.py "$host"
fi

# No interpreter: say which step makes the record, in the form the host reads, and exit 0 — a
# failing prompt hook can hold back the person's message.
notice="This clone has no interpreter recorded for its hooks; run \`python .agents/scripts/gw/harness.py . --links\` once, on Windows with \`py -3\` for \`python\`, which may be the Store stub."
case "$host" in
    cursor) printf '{"additional_context": "%s"}\n' "$notice" ;;
    *) printf '%s\n' "$notice" ;;
esac
exit 0
