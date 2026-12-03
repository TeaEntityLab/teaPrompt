"""Behavioral tests for scripts/install-skills.sh."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent.parent
INSTALL_SCRIPT = REPO_ROOT / "scripts" / "install-skills.sh"
SKILLS_SRC = REPO_ROOT / "reflective-prompt-library" / "skills"


@pytest.mark.skipif(shutil.which("bash") is None, reason="bash not available")
def test_install_skills_help_and_missing_dest():
    help_res = subprocess.run(
        ["bash", str(INSTALL_SCRIPT), "--help"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert help_res.returncode == 0, help_res.stderr
    assert "--dest DIR" in help_res.stdout

    err_res = subprocess.run(
        ["bash", str(INSTALL_SCRIPT)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert err_res.returncode != 0
    assert "--dest is required" in err_res.stderr


@pytest.mark.skipif(shutil.which("bash") is None, reason="bash not available")
def test_install_skills_copy_and_symlink_modes(tmp_path: Path):
    copy_dest = tmp_path / "copy-dest"
    res = subprocess.run(
        ["bash", str(INSTALL_SCRIPT), "--dest", str(copy_dest), "--mode", "copy", "--packs", "--examples"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, res.stderr
    assert (copy_dest / "reflective-dispatch" / "SKILL.md").is_file()
    assert (copy_dest / "flow-control-generator" / "TEMPLATES.md").is_file()
    assert (copy_dest / "examples" / "reflective-review.examples.md").is_file()

    link_dest = tmp_path / "link-dest"
    link_res = subprocess.run(
        ["bash", str(INSTALL_SCRIPT), "--dest", str(link_dest), "--mode", "symlink"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert link_res.returncode == 0, link_res.stderr
    assert (link_dest / "reflective-brief").is_symlink()
    assert not (link_dest / "flow-control-generator").exists()


@pytest.mark.skipif(
    shutil.which("bash") is None or shutil.which("git") is None,
    reason="bash/git not available",
)
def test_install_skills_pinned_mode(tmp_path: Path):
    dest = tmp_path / "pinned-dest"
    env = dict(os.environ)
    env["GIT_OPTIONAL_LOCKS"] = "0"
    res = subprocess.run(
        [
            "bash",
            str(INSTALL_SCRIPT),
            "--dest",
            str(dest),
            "--mode",
            "pinned",
            "--ref",
            "HEAD",
        ],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, res.stderr
    assert (dest / ".teaprompt-pins.tsv").is_file()
    assert (dest / "reflective-dispatch" / "SKILL.md").is_file()
    assert (dest / "reflective-review" / "SKILL.md").is_file()
    assert not (dest / "flow-control-generator").exists()


@pytest.mark.skipif(
    shutil.which("bash") is None or shutil.which("git") is None,
    reason="bash/git not available",
)
def test_pinned_mode_uses_the_installers_commit_from_another_directory(tmp_path):
    repo = tmp_path / "repo"
    script = repo / "scripts" / INSTALL_SCRIPT.name
    script.parent.mkdir(parents=True)
    shutil.copy2(INSTALL_SCRIPT, script)
    library = repo / "reflective-prompt-library"
    historical = library / "skills" / "reflective-historical" / "SKILL.md"
    historical.parent.mkdir(parents=True)
    historical.write_text("pinned content\n", encoding="utf-8")
    shutil.copy2(SKILLS_SRC.parent / "SKILL_INSTALLATION.md", library)
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    subprocess.run(["git", "add", "."], cwd=repo, check=True)
    subprocess.run(
        ["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.test",
         "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
         "commit", "-qm", "Pinned test revision"],
        cwd=repo,
        check=True,
    )
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip()
    historical.unlink()
    worktree_only = library / "skills" / "reflective-worktree" / "SKILL.md"
    worktree_only.parent.mkdir()
    worktree_only.write_text("unpinned content\n", encoding="utf-8")

    dest = tmp_path / "installed skills"
    res = subprocess.run(
        ["bash", str(script), "--mode", "pinned", "--ref", commit, "--dest", dest.name],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, res.stderr
    assert (dest / historical.parent.name / "SKILL.md").read_text() == "pinned content\n"
    assert not (dest / worktree_only.parent.name).exists()
    pin = (dest / ".teaprompt-pins.tsv").read_text().strip().split("\t")
    assert pin == [historical.parent.name, commit, historical.parent.relative_to(repo).as_posix()]


@pytest.mark.skipif(shutil.which("bash") is None, reason="bash not available")
def test_pinned_mode_rejects_source_override_without_writing(tmp_path):
    dest = tmp_path / "installed"
    res = subprocess.run(
        ["bash", str(INSTALL_SCRIPT), "--mode", "pinned", "--source", str(SKILLS_SRC),
         "--dest", str(dest)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode != 0
    assert "--source is not supported in pinned mode" in res.stderr
    assert not dest.exists()


@pytest.mark.skipif(
    shutil.which("make") is None or shutil.which("bash") is None,
    reason="make/bash not available",
)
def test_make_install_preserves_a_quoted_destination(tmp_path):
    dest = tmp_path / 'skills "quoted"'
    res = subprocess.run(
        ["make", "install", f"DEST={dest}"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, res.stderr
    assert (dest / "reflective-dispatch" / "SKILL.md").is_file()
