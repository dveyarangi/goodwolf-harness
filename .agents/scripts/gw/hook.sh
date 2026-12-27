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
# directory, a worktree's own record read first: a bare `python` may be the Windows Store stub, and `uv` is one machine's habit.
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
    # four of: the call before a tool is paid by every tool call. A linked worktree, whose `.git`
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

if python=$(interpreter); then
    # The payload is kept whole for the store's hook; it is read here only to tell a session's
    # start, where the installer's check runs and its one line — a tree whose installed blocks
    # are out of step with its rules files and settings — is handed to the store's hook, which
    # prints what it is handed, in the host's own form: first, or after a window's opening where it
    # is long. Nothing here may fail the host: a
    # check that cannot run says nothing.
    payload=$(mktemp 2>/dev/null || echo "${TMPDIR:-/tmp}/gw-hook-$$")
    cat > "$payload"
    # At a start in a worktree that lacks its host's link to the skills — a new worktree has none,
    # the links being outside every commit — the link step makes them, and its line joins the
    # installer's. Codex reads the skills in place and has no link.
    notice=""
    if grep -qiE 'hook_event_name"[[:space:]]*:[[:space:]]*"sessionstart"' "$payload" 2>/dev/null; then
        if [ -f .agents/scripts/gw/inject_rules.py ]; then
            notice=$("$python" .agents/scripts/gw/inject_rules.py --check --line 2>/dev/null)
        fi
        # A tree that lists files closed to agents, whose host is not set to hold the list, or whose
        # list still stands under its former name: the harness mechanism's line says so, and which
        # step sets it.
        # TODO q-j2ryiq: the former name is looked for until an update can say once what it asks.
        if { [ -f local.secrets.txt ] || [ -f local.closed.txt ]; } && [ -f .agents/scripts/gw/before_tool.py ]; then
            unheld=$("$python" .agents/scripts/gw/before_tool.py --line "$host" 2>/dev/null)
            if [ -n "$unheld" ]; then
                notice="${notice:+$notice
}$unheld"
            fi
        fi
        case "$host" in
            claude-code) link=.claude/skills ;;
            cursor) link=.cursor/skills ;;
            *) link="" ;;
        esac
        if [ -n "$link" ] && [ -d .agents/skills ] && [ -f .agents/scripts/gw/harness.py ] \
            && [ ! -e "$link" ] && [ ! -L "$link" ]; then
            linked=$("$python" .agents/scripts/gw/harness.py . --links --line 2>/dev/null)
            if [ -n "$linked" ]; then
                notice="${notice:+$notice
}$linked"
            fi
        fi
    fi
    # The harness mechanism's line, at every event: what changed in the entry file under a running
    # session, printed only at a message the agent reads. It decides by the payload it is handed.
    if [ -f .agents/scripts/gw/entry_notice.py ]; then
        moved=$("$python" .agents/scripts/gw/entry_notice.py --hook "$host" < "$payload" 2>/dev/null)
        if [ -n "$moved" ]; then
            notice="${notice:+$notice
}$moved"
        fi
    fi
    # The local time with its offset, last, at every event: the model has no clock between its
    # commands, and neither a person's message nor another session's carries one.
    zone=$(date +%z)
    notice="${notice:+$notice
}local time: $(date '+%Y-%m-%d %H:%M:%S') ${zone%??}:${zone#???}"
    GW_NOTICE="$notice" "$python" .agents/scripts/gw/questions.py --hook "$host" < "$payload"
    status=$?
    rm -f "$payload"
    exit $status
fi

# No interpreter: say which step makes the record, in the form the host reads, and exit 0 — a
# failing prompt hook can hold back the person's message.
notice="This clone has no interpreter recorded for its hooks; run \`python .agents/scripts/gw/harness.py . --links\` once, on Windows with \`py -3\` for \`python\`, which may be the Store stub."
case "$host" in
    cursor) printf '{"additional_context": "%s"}\n' "$notice" ;;
    *) printf '%s\n' "$notice" ;;
esac
exit 0
