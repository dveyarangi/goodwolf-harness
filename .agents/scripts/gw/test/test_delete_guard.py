# Mechanism: harness
"""What Cursor's call before a shell command is answered with, on a machine whose owner turned the
deletion guard on."""

from __future__ import annotations

import codecs
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from repository import SCRIPTS

import delete_guard

GUARD = SCRIPTS / "delete_guard.py"
PROJECT = r"D:\work\project"
TEMPORARY = r"C:\Users\ann\AppData\Local\Temp"
HOME = r"C:\Users\ann"
THE_COMMAND_OF_2026_12_23 = (
    '$home = Join-Path $env:TEMP "scratch"; if (Test-Path $home) { Remove-Item -Recurse -Force $home }'
)


def kinds(command: str, roots: tuple[str, ...] = (PROJECT,), home: str = HOME) -> list[str]:
    """Why a command is refused on a Windows machine, each reason by its kind; none where it passes."""
    found = delete_guard.refusals(command, roots=list(roots), temporary=[TEMPORARY], home=home, windows=True)
    return [refusal.kind for refusal in found]


def elsewhere(command: str) -> list[str]:
    """The same where a full path opens with `/`."""
    found = delete_guard.refusals(
        command, roots=["/home/ann/project"], temporary=["/tmp"], home="/home/ann", windows=False
    )
    return [refusal.kind for refusal in found]


class Commands(unittest.TestCase):
    def each(self, commands: tuple[str, ...], why: list[str]) -> None:
        for command in commands:
            with self.subTest(command=command):
                self.assertEqual(kinds(command), why)


class AValueGivenToHome(Commands):
    def test_the_command_that_deleted_a_users_folder_is_refused_for_home_first(self) -> None:
        self.assertEqual(kinds(THE_COMMAND_OF_2026_12_23), ["home", "not written out"])

    def test_every_way_of_giving_home_a_value_is_refused(self) -> None:
        self.each(
            (
                "$HOME='D:\\x'",
                "$global:home = 'D:\\x'",
                "${home} = 'D:\\x'",
                "$home += '\\x'",
                "$home++",
                "$home, $b = 1, 2",
                "$a, $home = 1, 2",
                "[string]$a, $home, $c = 1, 2, 3",
                "Set-Variable -Name home -Value D:\\x",
                "Set-Variable -Name:home -Value D:\\x",
                "Set-Variable `\n  -Name home -Value D:\\x",
                "Set-Variable -Value (Get-Date | Out-String) -Name home",
                "Set-Variable 'home' D:\\x",
                "New-Variable home D:\\x -Force",
                "sv home 1",
                'nv "home" 1',
                "set home D:\\x",
                "set -Value x -Name home",
                "Set -Name:home 1",
                "Get-Date | Tee-Object -Variable home",
                "Get-Item D:\\x -OutVariable home",
                "Get-Item D:\\x -ov home",
                "Set-Item variable:home D:\\x",
                "foreach ($home in $folders) { $home }",
                'powershell -Command "$home = 1"',
                "($home) = 'D:\\x'",
                "$home, $a.b = 1, 2",
                "$a[0], $home = 1, 2",
                "Set-Variable -Scope Local home (Join-Path $env:TEMP x)",
                "Set-Variable -Value x home",
                "New-Variable -Force home x",
                "sv -n home -va x",
                "Set-Variable -Name x -Value home",
                "Get-Item D:\\x -OutVar home",
                "Get-Date | Tee-Object -var home",
                'git commit -m "why $home = x fails"',
            ),
            ["home"],
        )

    def test_reading_home_and_naming_its_kin_pass(self) -> None:
        self.each(
            (
                "Get-ChildItem $home",
                "if ($home -eq 'C:\\Users\\ann') { 'here' }",
                "$homeDir = 'D:\\x'",
                "$env:HOME = 'D:\\x'",
                "$myhome = 1",
                'echo "$home"',
                '$x = "$home\\a"',
                "ls $HOME --color",
                "set HOME=C:\\x",
                "Set-Variable -Name x -Value $home",
                "Set-Variable -Name homes -Value 1",
                'git commit -m "set the home page"',
                "Get-Item D:\\x -Verbose home",
                "New-Item -Name home -ItemType Directory",
                "Get-Item D:\\x -OutVariable homes",
            ),
            [],
        )

    def test_home_anywhere_on_the_left_of_a_list_is_refused(self) -> None:
        self.each(
            (
                "($home, $a) = 1, 2",
                "$home, ($b) = 1, 2",
                "$home, $b[$c[0]] = 1, 2",
                "$a, $home, ${b} = 1, 2, 3",
                "$a, ($home), $b = 1, 2, 3",
                "[int]$home, [string]$b = 1, 2",
            ),
            ["home"],
        )
        self.each(
            ("Write-Host $home, $x; $y = 1", "if ($home, $x -contains 1) { $y = 2 }", "Write-Host $home, $x\n$y = 1"),
            [],
        )

    def test_home_stepped_up_or_down_or_given_a_value_where_it_has_none_is_refused(self) -> None:
        self.each(("++$home", "--$home", "$x = ++$home", "$home--", "$home ??= 'D:\\x'"), ["home"])

    def test_home_in_every_scope_is_refused(self) -> None:
        for scope in ("global", "script", "local", "private"):
            with self.subTest(scope=scope):
                self.assertEqual(kinds(f"${scope}:home = 1"), ["home"])
                self.assertEqual(kinds(f"Set-Variable -Name {scope}:home -Value 1"), ["home"])
                self.assertEqual(kinds(f"Get-Item D:\\x -OutVariable {scope}:home"), ["home"])

    def test_home_as_the_variable_of_a_foreach_is_refused_however_it_is_written(self) -> None:
        self.each(
            ("foreach (${home} in $x) {}", "foreach ($global:home in $x) {}", "foreach($HOME in $x) {}"),
            ["home"],
        )
        self.each(("foreach ($homes in $x) {}", "foreach ($f in $home) {}"), [])

    def test_set_with_home_alone_is_refused(self) -> None:
        self.each(("set home", "set home; echo done", "set 'home' 1", "Set-Item variable:\\home D:\\x"), ["home"])
        self.each(("set homedir", "set home.page 1"), [])

    def test_every_parameter_that_writes_a_variable_is_refused_with_home(self) -> None:
        for parameter in (
            "-ErrorVariable", "-WarningVariable", "-InformationVariable", "-PipelineVariable", "-OutVariable",
            "-ev", "-wv", "-iv", "-pv", "-ov", "-SessionVariable", "-sv", "-StatusCodeVariable",
            "-ResponseHeadersVariable", "-BindingVariable", "-ses", "-ErrorVar", "-AnyVar",
        ):  # fmt: skip
            with self.subTest(parameter=parameter):
                self.assertEqual(kinds(f"Invoke-WebRequest https://example.org {parameter} home"), ["home"])
        self.each(("Invoke-WebRequest https://example.org -Method home", "Get-Item D:\\x -e home"), [])


class ARecursiveDeletionOfItsOwn(Commands):
    def test_targets_written_out_in_full_inside_the_project_or_a_temporary_folder_pass(self) -> None:
        self.each(
            (
                r"Remove-Item -Recurse -Force D:\work\project\build",
                r'Remove-Item -Recurse -Force "D:\work\project\dist folder" -ErrorAction SilentlyContinue',
                r"Remove-Item D:\work\project\build -Recurse:$true -Confirm:$false",
                r"Remove-Item -Path D:\work\project\x -Recurse",
                r"Remove-Item -Recurse -Path:D:\work\project\x",
                r"ri -r -fo D:\work\project\x",
                "Remove-Item \u2013Recurse D:\\work\\project\\x",
                r"rm -rf D:/work/project/node_modules",
                r"rm -rf /d/work/project/node_modules",
                r"rm -r -- D:\work\project\x",
                r"rm -rf d:\WORK\Project\build",
                r"rd /S /Q D:\work\project\out",
                r"rd/s/q D:\work\project\out",
                r"del /f/s/q D:\work\project\build\*.tmp",
                r"Remove-Item -LiteralPath D:\work\project\a, D:\work\project\b -Recurse",
                r"Remove-Item -Recurse C:\Users\ann\AppData\Local\Temp\scratch-1 2>$null",
                r"Remove-Item -Recurse -Force D:\work\project\build 2>&1 | Out-Null",
                r"if (Test-Path D:\work\project\build) { Remove-Item -Recurse -Force D:\work\project\build }",
                r"rm -rf D:\work\project\build\*",
                r"rimraf D:\work\project\dist",
                r"cd D:\work; rm -r D:\work\project\x && echo done",
                "if [ -d D:/work/project/x ]; then rm -rf D:/work/project/x; fi",
                "rm -rf D:/work/project/a\nrm -rf D:/work/project/b",
                "find D:/work/project/src -name '*.pyc' -delete",
                "find D:/work/project/src -type d -name __pycache__ -exec rm -rf {} +",
                r"find D:/work/project/src -name '*.o' -exec rm -f {} \;",
            ),
            [],
        )

    def test_every_remover_and_every_sign_of_recursion_is_held(self) -> None:
        for remover in ("Remove-Item", "REMOVE-ITEM", "rm", "ri", "del", "erase", "rd", "rmdir", "rm.exe", "/bin/rm"):
            with self.subTest(remover=remover):
                self.assertEqual(kinds(rf"{remover} -r C:\Users\ann\Documents"), ["outside"])
        for sign in (
            "-r", "-R", "-rf", "-fR", "-Rfv", "-rfi", "-rd", "-rI", "-rfP", "-rfx", "--recursive", "--rec",
            "-Recurse", "-rec", "-RECURSE", "-Recurse:$true", "\u2013Recurse", "\u2014Recurse",
            "\u2015Recurse", "\u2212rf",
        ):  # fmt: skip
            with self.subTest(sign=sign):
                self.assertEqual(kinds(rf"rm {sign} C:\Users\ann\Documents"), ["outside"])
        for switches in ("/s", "/S", "/s /q", "/s/q", "/q/s", "/Q/S"):
            with self.subTest(switches=switches):
                self.assertEqual(kinds(rf"rd {switches} C:\Users\ann\Documents"), ["outside"])
        self.assertEqual(kinds(r"rimraf C:\Users\ann\Documents"), ["outside"])
        self.assertEqual(kinds(r"rd/s/q C:\Users\ann"), ["outside"])
        self.assertEqual(kinds(r"del /s/q/a:h C:\Users\ann\*"), ["outside"])
        self.assertEqual(kinds(r"del /q/a:h/s C:\Users\ann\*"), ["outside"])

    def test_cmds_sign_of_recursion_is_held_wherever_a_word_holds_it(self) -> None:
        for switches in ("/s/q/ah", "/ah/s", "/s/a-h", "/q /a:h /s", "/a:-h/s", "/AH/S"):
            with self.subTest(switches=switches):
                self.assertEqual(kinds(rf"del {switches} C:\Users\ann\*"), ["outside"])
                self.assertEqual(kinds(rf"del {switches} D:\work\project\build\*"), [])
        self.assertEqual(kinds(r"erase /ah/s C:\Users\ann\*"), ["outside"])
        self.assertEqual(kinds(r"del/ah/s C:\Users\ann\*"), ["outside"])
        self.assertEqual(kinds('cmd /c "del /ah/s/q C:\\Users\\ann\\*"'), ["unreadable"])
        self.assertEqual(kinds("del /ah old.log"), [], "an attribute is no sign")

    def test_cmds_switches_glued_behind_a_target_leave_the_target_judged_without_them(self) -> None:
        self.assertEqual(kinds(r"rd C:\Users\ann/s/q"), ["outside"])
        self.assertEqual(kinds(r"rd D:\work\project/s/q"), ["outside"], "the project itself")
        self.assertEqual(kinds(r"rd /s D:\work\project/q"), ["outside"], "the project itself")
        self.assertEqual(kinds(r"rd D:\work\project\out/s/q"), [])

    def test_a_switch_cmd_does_not_know_is_judged_as_a_target(self) -> None:
        self.assertEqual(kinds(r"rd /s /zz D:\work\project\out"), ["not written out"])
        self.assertEqual(kinds(r"del /s/zz D:\work\project\out\*"), ["outside"])

    def test_the_word_recurse_alone_and_a_splat_alone_are_each_a_sign(self) -> None:
        self.assertEqual(kinds("$o = @{ Recurse = $true }; Remove-Item C:\\Users\\ann -Force"), ["outside"])
        self.assertEqual(kinds("Remove-Item C:\\Users\\ann -Force; 'recursive'"), ["outside"])
        self.assertEqual(kinds("Remove-Item @gone"), ["not written out"])
        self.assertEqual(kinds("Remove-Item C:\\Users\\ann -Force; $o = @{ Force = $true }"), [])

    def test_a_listings_own_signs_of_recursion_hold_the_remover_it_feeds(self) -> None:
        self.each(
            (
                r"dir C:\Users\ann -s | del -Force",
                r"gci -s C:\Users\ann | ri",
                r"ls -s C:\Users\ann | rm",
                r"Get-ChildItem C:\Users\ann -s:$true | Remove-Item -Force",
                r"gci C:\Users\ann -Dep 3 | ri",
                r"gci C:\Users\ann -Dept:3 | ri -Force",
            ),
            ["not written out"],
        )
        self.each(("curl -s https://example.org/x -o x; rm x", "ln -s a b && rm old.txt", "gci -Debug | ri"), [])

    def test_a_target_outside_is_refused_as_outside(self) -> None:
        self.each(
            (
                r"Remove-Item -Recurse -Force C:\Users\ann",
                r"Remove-Item -Recurse D:\work\project",
                r"Remove-Item -Recurse D:\work\project" + "\\",
                r"Remove-Item -Recurse C:\Users\ann\AppData\Local\Temp",
                r"rm -rf D:\work\project\..\other",
                r"rm -rf D:\work\project\*",
                r"del /f/s/q C:\Users\ann\*.*",
                "rd /s /q C:\\",
                r"rm -rf /c/Users/ann",
                r"rm -rf /c",
                r"rm -rf D:\work\projects-other",
                r"rm -rf D:\work\project\build C:\Users\ann\x",
                r"rm -rf D:\work\project\build 2>&1 C:\Users\ann\y",
                r"Remove-Item -Recurse D:\work\project\a,C:\Users\ann\b",
                r"rm -r -fi C:\Users\ann D:\work\project\x",
                r"rm -r -ea C:\Users\ann D:\work\project\x",
                r"rm -r -iv C:\Users\ann D:\work\project\x",
                r"find /c/Users/ann -type d -exec rm -rf {} +",
                r"find D:/work/project/src C:/Users/ann -name x -delete",
            ),
            ["outside"],
        )

    def test_a_target_not_written_out_in_full_is_refused(self) -> None:
        self.each(
            (
                "Remove-Item -Recurse -Force $target",
                "rm -rf build",
                "rm -rf ./build",
                "rm -rf ~/x",
                r"rd /s /q %USERPROFILE%\x",
                r"rd /s /q D:\work\project\%X%",
                r"rd /s /q D:\work\project\!X!",
                r"rd /s /q D:\work\project\a=C:\Users\ann",
                r"rm -rf D:\work\project\$x",
                "rm -rf D:\\work\\project\\a`b",
                r"rm -rf D:\work\project\a<b",
                r"rd /s /q D:\work\project\a^b",
                r"rd /s /q D:\work\project\a>b",
                r"rm -rf D:\work\project\a#b",
                r'rm -rf "D:\work\project\.. "',
                r"rm -rf D:\work\project\x...",
                r"Remove-Item -Recurse -Force D:\work\project\sub\*\..\..\..\..",
                "rm -rf /tmp/x",
                r"rm -rf \\server\share\x",
                r"rm -rf C:Users",
                r"Remove-Item -Recurse HKLM:\Software\X",
                r"Get-ChildItem D:\work\project | Remove-Item -Recurse",
                'if [ -d "$d" ]; then rm -rf "$d"; fi',
                "rm -rf D:/work/project/build # clean",
                "find . -name '*.pyc' -delete",
                "find -L D:/work/project/src -name '*.o' -delete",
                r"$p = @{Path='C:\Users\ann'; Recurse=$true}; Remove-Item @p",
            ),
            ["not written out"],
        )

    def test_a_remover_with_no_sign_of_recursion_in_the_command_passes(self) -> None:
        self.each(
            (
                "Remove-Item $file -Force",
                "rm -f notes.txt",
                "del /q old.log",
                "Remove-Item -Force -ErrorAction SilentlyContinue x.txt",
                r"rmdir D:\elsewhere\empty",
                "Get-Content notes.txt -Raw | Out-Null; Remove-Item $tmp -Force",
                "if ($a -or $b) { Remove-Item $f }",
                "$s = $s -replace 'a','b'; Remove-Item $f -Verbose",
                r"Remove-Item (Join-Path $x y) -Force",
            ),
            [],
        )

    def test_a_sign_of_recursion_anywhere_holds_every_remover(self) -> None:
        self.each(
            (
                r"Get-ChildItem C:\Users\ann -Recurse | Remove-Item -Force",
                "gci -r D:\\x | ForEach-Object { Remove-Item $_.FullName -Force }",
                r"$files = Get-ChildItem C:\Users\ann -Recurse; $files | Remove-Item -Force",
                r"foreach ($f in Get-ChildItem C:\Users\ann -Recurse) { Remove-Item $f.FullName -Force }",
                r"Get-ChildItem C:\Users\ann -Depth 9 | Remove-Item -Force",
                r"cmd /c dir /s /b C:\Users\ann | ForEach-Object { del $_ }",
                "cp -r a b && rm old.txt",
                r"gci C:\Users\ann -Recurse | Remove-Item -Exclude D:\work\project\keep",
                r"gci C:\Users\ann -Recurse | Remove-Item -Filter D:\work\project\*",
            ),
            ["not written out"],
        )

    def test_a_word_rm_would_take_for_a_target_is_judged_as_one(self) -> None:
        for command in ("rm -r -iv build /tmp/x", "rm -rf -- -build /tmp/x", "rm -r -fi build /tmp/x"):
            with self.subTest(command=command):
                self.assertEqual(elsewhere(command), ["not written out"])
        self.assertEqual(elsewhere("rm -rf -- /tmp/x 2>/dev/null"), [])
        self.assertEqual(elsewhere("rm -rf -- /tmp/x /home/ann"), ["outside"])
        self.assertEqual(kinds(r"Remove-Item -Recurse -ev failed -ea SilentlyContinue D:\work\project\x"), [])

    def test_a_folder_that_protects_nothing_counts_for_nothing(self) -> None:
        for root in (HOME, "C:\\", r"C:\Users"):
            with self.subTest(root=root):
                self.assertEqual(kinds(r"rm -rf C:\Users\ann\Documents\x", roots=(root,)), ["outside"])
        self.assertEqual(kinds(r"rm -rf D:\x\y", roots=("D:\\",)), ["outside"], "a drive's root, the user's folder elsewhere")
        self.assertEqual(kinds(r"rm -rf D:\work\project\build", roots=()), ["outside"])
        self.assertEqual(kinds(r"rm -rf C:\Users\ann\AppData\Local\Temp\x", roots=()), [])

    def test_where_the_users_folder_is_not_known_no_folder_counts(self) -> None:
        self.assertEqual(kinds(r"rm -rf D:\work\project\build", home="~"), ["outside"])

    def test_a_path_from_the_root_is_the_full_form_elsewhere(self) -> None:
        self.assertEqual(elsewhere("rm -rf /home/ann/project/build"), [])
        self.assertEqual(elsewhere("rm -rf /tmp/scratch"), [])
        self.assertEqual(elsewhere("rm -rf /tmp"), ["outside"])
        self.assertEqual(elsewhere("rm -rf /home/ann"), ["outside"])
        self.assertEqual(elsewhere("rm -rfP /home/ann/Documents"), ["outside"])
        self.assertEqual(elsewhere("rm -rf /tmp/x 2>&1 /home/ann/y"), ["outside"])
        self.assertEqual(elsewhere("rm -rf /home/ann/project/sub/*/../../../.."), ["not written out"])
        self.assertEqual(elsewhere("rm -rf project/build"), ["not written out"])
        self.assertEqual(elsewhere("rm -rf /home/ann/Project/build"), ["outside"], "names differ by case there")

    @unittest.skipUnless(os.name == "nt", "a junction is Windows' own link")
    def test_a_target_under_a_link_that_leads_out_is_outside(self) -> None:
        with tempfile.TemporaryDirectory() as held:
            project, away = Path(held) / "project", Path(held) / "away"
            project.mkdir()
            away.mkdir()
            made = subprocess.run(
                ["cmd", "/c", "mklink", "/J", str(project / "link"), str(away)], capture_output=True, check=False
            )
            if made.returncode:
                self.skipTest("this machine makes no junction here")

            def where(target: Path) -> list[str]:
                found = delete_guard.refusals(
                    f'rm -rf "{target}"', roots=[str(project)], temporary=[], home=HOME, windows=True
                )
                return [refusal.kind for refusal in found]

            self.assertEqual(where(project / "sub"), [])
            self.assertEqual(where(project / "link" / "x"), ["outside"])
            self.assertEqual(where(project / "link"), ["outside"])


    @unittest.skipIf(os.name == "nt", "there a `..` after a link leads from where the link stands")
    def test_two_dots_after_a_link_lead_from_where_the_link_leads(self) -> None:
        with tempfile.TemporaryDirectory() as held:
            held = os.path.realpath(held)
            project, away = Path(held) / "project", Path(held) / "away" / "deep"
            project.mkdir()
            away.mkdir(parents=True)
            (project / "link").symlink_to(away, target_is_directory=True)

            def where(target: str) -> list[str]:
                found = delete_guard.refusals(
                    f"rm -rf {target}", roots=[str(project)], temporary=[], home="/home/ann", windows=False
                )
                return [refusal.kind for refusal in found]

            self.assertEqual(where(f"{project}/sub/../other"), [])
            self.assertEqual(where(f"{project}/link/../x"), ["outside"])


class ARecursiveDeletionThatIsNoCommandOfItsOwn(Commands):
    def test_inside_quotes_or_backticks_it_is_refused_even_where_its_target_is_sound(self) -> None:
        self.each(
            (
                'powershell -NoProfile -Command "Remove-Item -Recurse -Force D:\\work\\project\\build"',
                "bash -c 'rm -rf D:/work/project/build'",
                'cmd /c "rd /s /q D:\\work\\project\\out"',
                'cmd /c "rd /s/q C:\\Users\\ann"',
                "wsl sh -c 'rm -r /mnt/d/x'",
                'bash -c "rm -rf \\"$HOME\\""',
                'powershell -c "gci -r D:\\x | ri"',
                "python -c \"import os; os.system('rm -rf C:/Users/ann')\"",
                "python -c \"import subprocess; subprocess.run(['rm', '-rf', 'C:/Users/ann'])\"",
                "bash -c \"sh -c 'rm -rf /home/ann'\"",
                "powershell -Command \"Invoke-Expression 'Remove-Item -Recurse -Force C:\\Users\\ann'\"",
                "echo don't; bash -c \"rm -rf C:/Users/ann\"",
                "`rm -rf C:/Users/ann`",
                "echo `rm -rf C:/Users/ann`",
                "out=`rm -rf D:/work/project/old 2>&1`",
            ),
            ["unreadable"],
        )

    def test_after_another_program_it_is_refused(self) -> None:
        self.each(
            (
                "sudo rm -rf D:/work/project/build",
                "ls D:/work | xargs rm -rf",
                r"cmd /c rd /s /q D:\work\project\out",
                r"cmd /c rd /q/s C:\Users\ann",
                r"if exist D:\work\project\out rd /s /q D:\work\project\out",
                r"Start-Process rimraf D:\work\project\dist",
                "timeout 5 rm -rf D:/work/project/x",
                "npx rimraf dist",
                r"uv run rm -rf C:\Users\ann",
                r"yarn rimraf C:\Users\ann",
                r"npm exec rimraf C:\Users\ann",
                r"pnpm dlx rimraf C:\Users\ann",
                r"npx rimraf@5 C:\Users\ann",
                r"pnpm dlx rimraf@4 C:\Users\ann",
                r"bunx rimraf@5.0.1 C:\Users\ann",
                r"npx @isaacs/rimraf@5 C:\Users\ann",
                "node -e \"del('C:/Users/ann', {recursive:true})\"",
                r"gci C:\Users\ann -Recurse | % { [IO.File]::Delete($_.FullName) }",
                r"docker run --rm -v C:\Users\ann:/data alpine rm -rf /data",
                "git submodule foreach rm -rf build",
                "find /c/Users/ann -type d -name cache -exec sudo rm -rf {} +",
                "find /c/Users/ann -type d -exec env rm -rf {} +",
                r"find D:/work/project/sub -maxdepth 0 -exec rm -rf C:/Users/ann/Documents \;",
                r"Get-ChildItem C:\Users\ann -Recurse | ForEach-Object { $_.Delete() }",
            ),
            ["unreadable"],
        )

    def test_with_an_argument_bracketed_braced_or_carried_over_a_line_it_is_refused(self) -> None:
        self.each(
            (
                r"Remove-Item -Recurse (Join-Path D:\work\project build)",
                "Remove-Item (Join-Path $env:USERPROFILE 'Documents') -Recurse -Force",
                "Remove-Item -Path (Join-Path $root 'build') -Recurse -Force",
                "Remove-Item $(Resolve-Path ~) -Recurse -Force",
                r"Remove-Item ${env:USERPROFILE}\Documents -Recurse -Force",
                r"$t = 'C:\Users\ann'; Remove-Item -Path ($t) -Recurse -Force",
                '$dir = Join-Path $env:TEMP "s"; if (Test-Path $dir) { Remove-Item (Resolve-Path $dir) -Recurse -Force }',
                "rm ${HOME}/x -rf",
                "rm $(pwd)/x -rf",
                "rm -rf $(pwd)/x",
                'Remove-Item -Recurse -Force D:\\work\\project\\build, (Join-Path $env:USERPROFILE "x")',
                "Remove-Item -Recurse -Force D:\\work\\project\\a,\n    C:\\Users\\ann\\Documents",
                "rm -rf D:/work/project/out/{a,b} C:/Users/ann/Documents",
                r"rd /s /q D:\work\project\a;C:\Users\ann",
                r"rd /s /q D:\work\project\(old) C:\Users\ann",
                r"if ($x) { Remove-Item -Recurse D:\work\project\a } C:\Users\ann",
                r"rd /s /q D:\work\project\(old) 2>nul C:\Users\ann",
                r"rd /s /q D:\work\project\(old) catch C:\Users\ann",
                r"rd /s /q D:\work\project\(old)(2) C:\Users\ann",
                r"rd /s /q D:\work\project\(old)) C:\Users\ann",
                r"Remove-Item -Recurse D:\work\project\(old)",
                r"(Remove-Item -Recurse D:\work\project\a) 2>$null C:\Users\ann",
                r"((Remove-Item -Recurse D:\work\project\a)) C:\Users\ann",
                r"try { Remove-Item -Recurse D:\work\project\a } catch C:\Users\ann",
                r"try { Remove-Item -Recurse D:\work\project\a } catch C:\Users\ann { 1 }",
                r"try { Remove-Item -Recurse D:\work\project\a } catch [IOException] C:\Users\ann { 1 }",
                r"if ($a) { Remove-Item -Recurse D:\work\project\a } else C:\Users\ann",
                r"if ($a) { Remove-Item -Recurse D:\work\project\a } { C:\Users\ann }",
                r"{ Remove-Item -Recurse D:\work\project\a ) C:\Users\ann",
            ),
            ["unreadable"],
        )
        self.assertEqual(elsewhere("rm -rf /tmp/x} /home/ann"), ["unreadable"])
        self.assertEqual(elsewhere("(rm -rf /tmp/x) /home/ann"), ["unreadable"])
        for command in (
            "rm -rf /tmp/x} 2>/dev/null /home/ann",
            "rm -rf /tmp/x}} /home/ann",
            "(rm -rf /tmp/x) 2>/dev/null /home/ann",
            "{ rm -rf /tmp/x } > /tmp/log /home/ann",
            "( (rm -rf /tmp/x) ) /home/ann",
        ):
            with self.subTest(command=command):
                self.assertEqual(elsewhere(command), ["unreadable"])

    def test_cmds_own_remover_ended_by_a_semicolon_is_refused_where_cmds_sign_stands(self) -> None:
        self.each(
            (
                r"rd /s /q D:\work\project\x ; C:\Users\ann",
                r"rd /s /q D:\work\project\x; C:\Users\ann",
                r"del /s /q D:\work\project\x\* ; C:\Users\ann\*",
                r"rd /s /q D:\work\project\x; echo done",
                r"rd D:\work\project\x; C:\Users\ann /s",
            ),
            ["unreadable"],
        )
        self.each(
            (
                "rm -rf D:/work/project/a;echo done",
                r"Remove-Item -Recurse D:\work\project\a;Write-Host done",
                r"rd -Recurse D:\work\project\x; echo done",
            ),
            [],
        )

    def test_what_closes_a_block_after_a_deletion_of_its_own_passes(self) -> None:
        self.each(
            (
                r"try { Remove-Item -Recurse -Force D:\work\project\build } catch { Write-Host no }",
                r"try { Remove-Item -Recurse D:\work\project\build } catch [System.IO.IOException] { 1 } finally { 2 }",
                r"if ($a) { Remove-Item -Recurse D:\work\project\a } elseif ($b) { 1 } else { 2 }",
                r"if ($a) { Remove-Item -Recurse D:\work\project\a } else { Remove-Item -Recurse D:\work\project\b }",
                r"(Remove-Item -Recurse D:\work\project\a) 2>$null",
                "(rm -rf D:/work/project/a) > D:/work/project/log.txt; echo done",
                r"do { Remove-Item -Recurse D:\work\project\a } while ($more)",
                r"if exist D:\work\project\out (rd /s /q D:\work\project\out) else (echo none)",
                r"((Remove-Item -Recurse D:\work\project\a))",
                r"(Remove-Item -Recurse D:\work\project\a) 2>&1 | Out-Null",
                r"& { Remove-Item -Recurse D:\work\project\a } *> D:\work\project\log.txt",
                r"try { Remove-Item -Recurse D:\work\project\a } catch [IOException], [ArgumentException] { 1 }",
            ),
            [],
        )

    def test_text_that_only_mentions_a_recursive_deletion_is_refused_the_same(self) -> None:
        self.each(
            ('git commit -m "rm -rf of the old caches"', "grep -rn rm src", 'echo "rm -r"'),
            ["unreadable"],
        )

    def test_a_programs_own_deletion_passes(self) -> None:
        self.each(
            (
                "git rm -r --cached docs",
                "docker rm -f box",
                "docker volume rm -f data --recursive",
                "docker run --rm -v x:y image",
                "aws s3 rm s3://bucket/key --recursive",
                "npm install rimraf --save-dev",
                "pnpm add -D rimraf del",
                "npm rm rimraf",
                "npm install rimraf@5 --save-dev",
                "podman volume rm -f data --recursive",
                "gsutil rm -r gs://bucket/x",
                "yarn add rimraf",
                "bun add rimraf",
            ),
            [],
        )

    def test_words_that_only_look_like_a_deletion_pass(self) -> None:
        self.each(
            (
                'echo "removed"',
                r"Get-ChildItem -Recurse D:\work",
                'git commit -m "remove the -r flag"',
                "ls -R",
                "grep -rn rmtree src",
                "powershell -ExecutionPolicy Bypass -File build.ps1",
                "node -e \"console.log('x')\"",
                r"(Get-Item D:\work\project\a.txt).Delete()",
                r"[IO.File]::Delete('D:\work\project\a.txt')",
                "git add -- .agents/scripts/gw/delete_guard.py",
            ),
            [],
        )

    def test_no_word_passed_as_no_sign_of_recursion_could_be_a_cluster_of_rms_flags(self) -> None:
        flags = {flag.lower() for flag in delete_guard.FLAGS_OF_RM}
        for word in delete_guard.NO_SIGN_OF_RECURSION:
            with self.subTest(word=word):
                self.assertTrue(set(word) - flags)


class ATreeDeletedByOtherMeans(Commands):
    def test_powershell_given_an_encoded_command_is_refused(self) -> None:
        self.each(
            (
                "powershell -EncodedCommand UgBlAG0AbwB2AGUALQBJAHQAZQBtAA==",
                "pwsh -enc AAAA",
                "powershell.exe -NoProfile -e AAAA",
                "cmd /c powershell -enc AAAA",
                "start powershell -EncodedCommand AAAA",
                "powershell /e AAAA",
                "powershell -ec AAAA",
                "pwsh -enco AAAA",
                "powershell -encoded AAAA",
            ),
            ["unreadable"],
        )

    def test_a_tree_deleting_call_written_in_the_command_is_refused(self) -> None:
        for call in (
            "shutil.rmtree('build')", "shutil.rmtree ('build')", "fs.rmSync('x')", "fs.rmdirSync('x')",
            "fse.removeSync('x')", "fs.rm('x', cb)", "fs.rmdir(p, cb)", "fs.promises.rm('x')", "remove_tree('x')",
            "std::fs::remove_dir_all(p)", "os.RemoveAll(p)", "FileUtils.rm_rf 'x'", "FileUtils.rm_r 'x'",
            "[IO.Directory]::Delete($p, $true)", "[io.directory]::delete('C:\\Users\\ann', $true)",
            "[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory($p, 'DeleteAllContents')",
            "(Get-Item C:\\Users\\ann).Delete($true)", "(Get-Item C:\\Users\\ann).Delete(1)",
            "$fso.DeleteFolder('C:\\Users\\ann')", "fse.remove('x')", "fs.remove('x')",
            "require('fs-extra').remove('x')", "require(\\\"fs-extra\\\").remove('x')", "fs.emptyDirSync('x')", "fse.emptyDir('x')",
            "Deno.remove('x', {recursive: true})", "FileUtils.remove_dir('x')", "FileUtils.remove_dir 'x'",
            "rmtree \"x\"", "rmtree \\\"x\\\"", "File(p).deleteRecursively()", "new File(p).deleteDir()",
        ):  # fmt: skip
            with self.subTest(call=call):
                self.assertEqual(set(kinds(f"run {call}")), {"unreadable"})


class TheGuardsOwnFiles(Commands):
    def test_a_command_that_names_them_is_refused(self) -> None:
        self.each(
            (
                r'& "D:\py\python.exe" "C:\ProgramData\Cursor\hooks\gw_delete_guard.py" --remove',
                r"Remove-Item C:\ProgramData\Cursor\hooks.json",
                r"notepad $env:ProgramData\Cursor\hooks.json",
                "type C:/programdata/cursor/hooks.json",
                "cat /etc/cursor/hooks.json",
                "python .agents/scripts/gw/delete_guard.py --place D:/x --install; copy D:/x/hooks/GW_DELETE_GUARD.py E:/",
                "python .agents/scripts/gw/delete_guard.py --remove",
                "python .agents/scripts/gw/delete_guard.py --install",
                r"py D:\core\.agents\scripts\gw\Delete_Guard.py --install --place D:\x",
                r"del D:\x\hooks\gw_delete_guard.py",
                "Remove-Item gw_delete_guard.py",
                "type GW_DELETE_GUARD.PY",
                "cat /Library/Application\\ Support/Cursor/hooks.json",
                "cat '/Library/Application Support/Cursor/hooks.json'",
                "cat /Library/Application' 'Support/Cursor/hooks.json",
                "python -c \"open('C:\\\\ProgramData\\\\Cursor\\\\hooks.json','w')\"",
                "node -e \"fs.writeFileSync('C:\\\\ProgramData\\\\Cursor\\\\hooks.json','')\"",
                r"type %ProgramData%\Cursor\hooks.json",
                r"type ${env:ProgramData}\Cursor\hooks.json",
                r"type $env:ALLUSERSPROFILE\Cursor\hooks.json",
                r"type C:\ProgramData\.\Cursor\hooks.json",
                "cat /etc//cursor/hooks.json",
                "cat /etc/./cursor/hooks.json",
                'python -c "import delete_guard as g; g.remove(p)"',
                'python -c "import delete_guard; delete_guard.install (p)"',
            ),
            ["the guard"],
        )

    def test_reading_the_guards_script_and_naming_a_neighbour_of_its_place_pass(self) -> None:
        self.each(
            (
                "python .agents/scripts/gw/delete_guard.py --status",
                "git commit -m guard -- .agents/scripts/gw/delete_guard.py",
                "cat /etc/cursor-server/settings.json",
                r"dir C:\ProgramData\CursorBackup",
                "pip install --remove-orphans x",
                "ls /etc; cursor --version",
                r"dir C:\ProgramData; cursor .",
                "python -c \"import delete_guard; print(delete_guard.USAGE)\"",
            ),
            [],
        )

    def test_a_projects_own_hook_file_is_not_theirs(self) -> None:
        self.each(("cat .cursor/hooks.json", r"notepad D:\work\project\.cursor\hooks.json"), [])


def call(payload: bytes, guard: Path = GUARD) -> tuple[int, dict]:
    """The guard run as Cursor runs it: the payload on its standard input, its exit and answer."""
    ran = subprocess.run([sys.executable, str(guard)], input=payload, capture_output=True, check=False)
    return ran.returncode, json.loads(ran.stdout.decode("utf-8"))


class CursorsCall(unittest.TestCase):
    def payload(self, command: str, **more: object) -> bytes:
        return json.dumps({"hook_event_name": "beforeShellExecution", "command": command, **more}).encode("utf-8")

    def test_the_command_of_2026_12_23_is_refused_and_the_agent_is_told_why(self) -> None:
        status, answer = call(self.payload(THE_COMMAND_OF_2026_12_23, workspace_roots=[PROJECT]))
        self.assertEqual((status, answer["permission"]), (0, "deny"))
        self.assertIn("$home", answer["agent_message"])
        self.assertIn("$home", answer["user_message"])

    def test_a_command_that_deletes_nothing_passes(self) -> None:
        self.assertEqual(call(self.payload("git status")), (0, {"permission": "allow"}))

    def test_a_deletion_inside_the_open_project_passes_and_one_beside_it_is_refused(self) -> None:
        # The process reads paths in this machine's own form.
        project = PROJECT if os.name == "nt" else "/work/project"
        inside = self.payload(f'rm -rf "{project}/build"', workspace_roots=[project])
        self.assertEqual(call(inside)[1], {"permission": "allow"})
        beside = self.payload(f'rm -rf "{project}-other"', workspace_roots=[project])
        self.assertEqual(call(beside)[1]["permission"], "deny")
        with tempfile.TemporaryDirectory() as scratch:
            in_a_temporary_folder = self.payload(f'rm -rf "{scratch}"', workspace_roots=[])
            self.assertEqual(call(in_a_temporary_folder)[1], {"permission": "allow"})

    def test_the_agent_is_told_what_to_write_instead(self) -> None:
        answer = call(self.payload("rm -rf build"))[1]
        self.assertIn("not written out", answer["agent_message"])
        self.assertIn("full path inside the open project or a temporary folder", answer["agent_message"])
        self.assertIn("Do not reach the same deletion another way", answer["agent_message"])

    def test_a_payload_is_read_by_its_mark(self) -> None:
        marked = codecs.BOM_UTF16_LE + self.payload("$home = 1").decode("utf-8").encode("utf-16-le")
        self.assertIn("$home", call(marked)[1]["agent_message"])
        self.assertEqual(call(codecs.BOM_UTF8 + self.payload("git status"))[1], {"permission": "allow"})

    def test_a_call_it_cannot_read_is_refused(self) -> None:
        not_utf8 = '{"command": "git status", "cwd": "D:\\\\dev\\\\é"}'.encode("cp1252")
        deep = b'{"command": "git status", "x": ' + b"[" * 100_000 + b"]" * 100_000 + b"}"
        for payload in (b"", b"not json", b"[]", b"null", b'{"cwd": "D:/x"}', b'{"command": 7}', not_utf8, deep):
            with self.subTest(payload=payload[:40]):
                status, answer = call(payload)
                self.assertEqual((status, answer["permission"]), (0, "deny"))
                self.assertIn("could not read", answer["agent_message"])

    def test_a_fault_of_its_own_is_refused_and_only_the_owner_is_told_how_to_turn_it_off(self) -> None:
        with mock.patch.object(delete_guard, "refusals", side_effect=RuntimeError("broken")):
            answer = delete_guard.answer_to('{"command": "git status"}')
        self.assertEqual(answer["permission"], "deny")
        self.assertIn("broken", answer["agent_message"])
        self.assertNotIn("--remove", answer["agent_message"])
        self.assertIn("--remove", answer["user_message"])

    def test_whatever_breaks_the_call_it_is_answered_with_a_refusal_and_exits_clean(self) -> None:
        with (
            mock.patch.object(delete_guard, "_the_payload", return_value="{}"),
            mock.patch.object(delete_guard, "answer_to", side_effect=KeyboardInterrupt),
            mock.patch("sys.stdout") as said,
        ):
            self.assertEqual(delete_guard.main([]), 0)
        answer = json.loads("".join(written.args[0] for written in said.write.call_args_list))
        self.assertEqual(answer["permission"], "deny")
        self.assertIn("KeyboardInterrupt", answer["agent_message"])

    def test_open_folders_that_are_no_list_of_texts_are_refused_or_count_for_nothing(self) -> None:
        self.assertEqual(call(self.payload("git status", workspace_roots=7))[1]["permission"], "deny")
        answer = call(self.payload(f'rm -rf "{PROJECT}/build"', workspace_roots=[7, None]))[1]
        self.assertEqual(answer["permission"], "deny")

    def test_a_call_it_does_not_know_is_no_answer(self) -> None:
        ran = subprocess.run([sys.executable, str(GUARD), "--what"], input=b"", capture_output=True, check=False)
        self.assertEqual((ran.returncode, ran.stdout), (2, b""))


class TheMachinesPlace(unittest.TestCase):
    """The owner's commands, in a folder standing in for the place a host reads for the machine."""

    def setUp(self) -> None:
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.place = Path(workspace.name) / "Cursor"
        self.hooks = self.place / "hooks.json"
        self.copy = self.place / "hooks" / "gw_delete_guard.py"

    def run_guard(self, call: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(GUARD), call, "--place", str(self.place)],
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def held(self) -> dict:
        return json.loads(self.hooks.read_text(encoding="utf-8"))

    def entries(self) -> list[dict]:
        return self.held()["hooks"].get("beforeShellExecution", [])

    def holds(self, held: dict) -> None:
        self.place.mkdir(exist_ok=True)
        self.hooks.write_text(json.dumps(held), encoding="utf-8")

    def test_an_install_writes_the_copy_and_an_entry_that_refuses_on_failure(self) -> None:
        self.assertEqual(self.run_guard("--install").returncode, 0)
        self.assertEqual(self.copy.read_bytes(), GUARD.read_bytes())
        (entry,) = self.entries()
        self.assertIs(entry["failClosed"], True)
        self.assertEqual(entry["timeout"], 30)
        self.assertIn(sys.executable, entry["command"])
        self.assertIn(str(self.copy), entry["command"])
        self.assertEqual(self.held()["version"], 1)

    def test_an_install_says_how_to_turn_the_guard_off_in_the_place_it_was_given(self) -> None:
        said = self.run_guard("--install").stdout
        self.assertIn(f'--remove --place "{self.place}"', said)
        with mock.patch.object(delete_guard, "_the_machines_place", return_value=self.place):
            self.assertNotIn("--place", delete_guard.install(self.place))

    def test_a_hook_file_written_with_a_mark_is_read_and_what_it_holds_is_left(self) -> None:
        self.place.mkdir()
        held = json.dumps({"hooks": {"stop": [{"command": "bell.sh"}]}}).encode("utf-8")
        self.hooks.write_bytes(codecs.BOM_UTF8 + held)
        self.assertEqual(self.run_guard("--install").returncode, 0)
        self.assertEqual(self.held()["hooks"]["stop"], [{"command": "bell.sh"}])
        self.assertEqual(len(self.entries()), 1)

    def test_an_install_leaves_what_the_file_already_holds(self) -> None:
        mentions = {"command": f'python wrapper.py --log "{self.copy}.log"'}
        self.holds({
            "note": "the owner's, é",
            "hooks": {"beforeShellExecution": [{"command": "audit.sh"}, mentions], "stop": [{"command": "bell.sh"}]},
        })  # fmt: skip
        self.assertEqual(self.run_guard("--install").returncode, 0)
        self.assertEqual(self.run_guard("--install").returncode, 0)
        now = self.held()
        self.assertEqual((now["note"], now["hooks"]["stop"]), ("the owner's, é", [{"command": "bell.sh"}]))
        self.assertEqual(now["version"], 1, "a file that names no version is given the one the host asks for")
        self.assertEqual(self.entries()[:2], [{"command": "audit.sh"}, mentions])
        self.assertEqual(len(self.entries()), 3, "a second install replaces the guard's entry")
        self.assertIn("é", self.hooks.read_text(encoding="utf-8"))

    def test_a_removal_takes_out_the_guards_entry_alone_and_its_copy(self) -> None:
        mentions = {"command": "D:\\tools\\my-own\\gw_delete_guard.py --mine"}
        self.holds({"version": 2, "hooks": {"beforeShellExecution": [{"command": "audit.sh"}, mentions]}})
        self.run_guard("--install")
        self.assertEqual(self.run_guard("--remove").returncode, 0)
        self.assertEqual(self.entries(), [{"command": "audit.sh"}, mentions])
        self.assertEqual(self.held()["version"], 2)
        self.assertFalse(self.copy.exists())

    @unittest.skipUnless(os.name == "nt", "names differ by case elsewhere")
    def test_a_removal_knows_its_entry_by_the_folder_in_other_letter_case(self) -> None:
        self.run_guard("--install")
        shouted = subprocess.run(
            [sys.executable, str(GUARD), "--remove", "--place", str(self.place).upper()],
            capture_output=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(shouted.returncode, 0)
        self.assertEqual(self.entries(), [])
        self.assertFalse(self.copy.exists())

    def test_a_removal_that_empties_the_event_leaves_no_event(self) -> None:
        self.run_guard("--install")
        self.run_guard("--remove")
        self.assertEqual(self.held()["hooks"], {})

    def test_a_hook_file_it_cannot_read_stops_the_install_with_nothing_written(self) -> None:
        self.place.mkdir()
        for held in ("not json", "[]", '{"hooks": []}', '{"hooks": {"beforeShellExecution": {}}}', '{"n": 1e999}'):
            with self.subTest(held=held):
                self.hooks.write_text(held, encoding="utf-8")
                ran = self.run_guard("--install")
                self.assertEqual(ran.returncode, 1)
                self.assertIn(str(self.hooks), ran.stderr)
                self.assertEqual(self.hooks.read_text(encoding="utf-8"), held)
                self.assertFalse(self.copy.exists())

    def test_the_status_says_whether_the_guard_stands_and_whether_its_copy_is_cores(self) -> None:
        self.assertIn("not installed", self.run_guard("--status").stdout)
        self.run_guard("--install")
        self.assertIn("the copy is this script", self.run_guard("--status").stdout)
        self.copy.write_text("# older\n", encoding="utf-8")
        self.assertIn("the copy differs from this script", self.run_guard("--status").stdout)
        self.copy.unlink()
        self.assertIn("the copy is missing", self.run_guard("--status").stdout)

    def test_the_installed_copy_answers_a_call(self) -> None:
        self.run_guard("--install")
        payload = json.dumps({"command": "rm -rf ~"}).encode("utf-8")
        self.assertEqual(call(payload, guard=self.copy)[1]["permission"], "deny")

    @unittest.skipUnless(os.name == "nt", "the entry's form for PowerShell is Windows' own")
    def test_the_entry_runs_through_powershell_with_the_payload_piped_in(self) -> None:
        self.run_guard("--install")
        (entry,) = self.entries()
        ran = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", entry["command"]],
            input=json.dumps({"command": "rm -rf ~"}).encode("utf-8"),
            capture_output=True,
            check=False,
        )
        answer = json.loads(ran.stdout.decode("utf-8"))
        self.assertEqual(answer["permission"], "deny")
        self.assertIn("not written out", answer["agent_message"])


class TheMachinesOwnPlace(unittest.TestCase):
    """The place a host reads for the whole machine, while no judge has passed the guard."""

    def test_an_install_there_is_refused_and_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as workspace:
            place = Path(workspace) / "Cursor"
            with (
                mock.patch.object(delete_guard, "_the_machines_place", return_value=place),
                mock.patch("sys.stderr") as said,
            ):
                self.assertEqual(delete_guard.main(["--install"]), 1)
            self.assertFalse(place.exists())
            self.assertIn("no judge has passed", "".join(call.args[0] for call in said.write.call_args_list))

    def test_the_same_place_given_by_name_is_refused_too(self) -> None:
        with tempfile.TemporaryDirectory() as workspace:
            place = Path(workspace) / "Cursor"
            for named in (str(place), str(place / "hooks" / ".."), str(place) + os.sep):
                with (
                    self.subTest(named=named),
                    mock.patch.object(delete_guard, "_the_machines_place", return_value=place),
                    mock.patch("sys.stderr") as said,
                ):
                    self.assertEqual(delete_guard.main(["--install", "--place", named]), 1)
                    self.assertFalse(place.exists())
                    self.assertIn(
                        "no judge has passed", "".join(call.args[0] for call in said.write.call_args_list)
                    )

    def test_another_folder_given_by_name_is_installed_into(self) -> None:
        with tempfile.TemporaryDirectory() as workspace:
            machines, chosen = Path(workspace) / "Cursor", Path(workspace) / "chosen"
            with (
                mock.patch.object(delete_guard, "_the_machines_place", return_value=machines),
                mock.patch("sys.stdout"),
            ):
                self.assertEqual(delete_guard.main(["--install", "--place", str(chosen)]), 0)
            self.assertTrue((chosen / "hooks.json").is_file())
            self.assertFalse(machines.exists())


if __name__ == "__main__":
    unittest.main()
