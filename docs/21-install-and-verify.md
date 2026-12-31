<a id="安装与复验"></a>
# Installation and verification

> English (canonical) | [简体中文](zh-CN/21-install-and-verify.md)

<a id="python-版本"></a>
## Python versions

Minimum supported Python is 3.10. The v0.2.0 [GitHub Actions run 52284252115](https://github.com/jaddele/AI-Video-Workflow/actions/runs/52284252115) passed six jobs: Python 3.10, 3.11 and 3.14 on Ubuntu 24.04 and Windows Server 2022. Python 3.12/3.13 are outside that matrix. Use Python 3, commonly `python3` on Unix. Below, `python` means the selected interpreter.

Python handles configuration, timebases, validation and media subprocesses. FFmpeg and ffprobe are external commands installed independently; a Python package or virtual environment does not supply these binaries. They are needed for media generation/validation, the complete Timeline integration suite and v1/v2 synthetic examples. Without them, Workflow tests, public docs and independent Markdown/Schema review remain available. Byte-exact revalidation requires pinned FFmpeg version, build and arguments.

## Windows

From the Windows section of the [FFmpeg download page](https://ffmpeg.org/download.html), open [Gyan builds](https://www.gyan.dev/ffmpeg/builds/), download `ffmpeg-release-essentials.zip` and open PowerShell in the download directory. These steps extract into a new directory and enable both tools in the current terminal.

```powershell
$zip = Join-Path (Get-Location).Path 'ffmpeg-release-essentials.zip'
$dest = Join-Path (Get-Location).Path 'ffmpeg-tools'
if (Test-Path -LiteralPath $dest) { throw 'Choose a new extraction directory' }
Expand-Archive -LiteralPath $zip -DestinationPath $dest
$ffmpeg = @(Get-ChildItem -LiteralPath $dest -Filter ffmpeg.exe -File -Recurse)
if ($ffmpeg.Count -ne 1) { throw 'Expected one ffmpeg.exe in the archive' }
$bin = $ffmpeg[0].DirectoryName
if (!(Test-Path -LiteralPath (Join-Path $bin 'ffprobe.exe') -PathType Leaf)) { throw 'Missing ffprobe.exe' }
$env:Path = "$bin;$env:Path"
python --version
ffmpeg -version
ffprobe -version
```

For persistent use, add the same `bin` directory to Windows user PATH and open a new terminal. For an older baseline, obtain that historical build and verify the full version; current downloads are not guaranteed to match.

Creating test file/directory symlinks under normal privileges may produce `WinError 1314`, meaning the process lacks symlink creation permission. Relevant Timeline cases call `skipTest`; skipped methods/subtests do not count as PASS. If Windows Developer Mode is already enabled or the terminal has symlink privileges, rerun `python -B tools/ci_tests.py timeline` and inspect skip records for actual coverage. See [Python symlink permissions](https://docs.python.org/3.14/library/os.html#os.symlink).

## Linux

On Debian/Ubuntu, install through the distribution package manager. If Ubuntu 24.04 cannot find `ffmpeg`, check whether Universe is enabled. Package installation needs administrator privileges. [Ubuntu package](https://packages.ubuntu.com/noble/ffmpeg)

```sh
sudo apt update
sudo apt install ffmpeg
python3 --version
ffmpeg -version
ffprobe -version
```

## macOS

With Homebrew already installed, use its formula. Set up the shell environment according to the Homebrew installer before running these commands. [Homebrew FFmpeg formula](https://formulae.brew.sh/formula/ffmpeg)

```sh
brew install ffmpeg
python3 --version
ffmpeg -version
ffprobe -version
```

Once dependencies are ready, run `python -B tools/ci_tests.py workflow` and `python -B tools/ci_tests.py timeline` from repository root. Installation steps are based on official documentation. Hosted CI covers Ubuntu and Windows; macOS installation/execution lacks equivalent revalidation evidence.

<a id="skill-的安装发现与激活"></a>
## Skill installation, discovery and activation

Work from repository root. Install [Video Workflow](../skills/video-workflow) or [Video Reverse Analysis](../skills/video-reverse-analysis) by copying the complete same-named directory, preserving SKILL.md and relative references. Include reverse analysis's `references/`. The production Skill uses public repository docs/templates, so execution must locate this repository root.

| Host | Project installation example | Discovery evidence and explicit invocation |
| --- | --- | --- |
| Codex CLI or a host supporting this mechanism | `.agents/skills/video-workflow/` under repository root | Start from root, find it through `/skills` or the selector, then explicitly select it or invoke `$video-workflow`. |
| Claude Code | `.claude/skills/video-workflow/` under repository root | Start in the same repository, confirm `/video-workflow` appears and invoke it. |
| Other platforms | Use the location/import method in that host's public documentation | Use its Skill list, execution receipt or explicit import. Alternatively provide repository SKILL.md path and follow the manual workflow. |

Platform documentation governs paths. [OpenAI Skill guide](https://learn.chatgpt.com/docs/build-skills) · [Claude Code Skill guide](https://code.claude.com/docs/en/skills)

PowerShell project installation example follows. Replace `$hostSkills` with the host's directory. If already installed, compare provenance/digests before replacement.

```powershell
$skillName = 'video-reverse-analysis'
$src = Join-Path (Get-Location).Path "skills/$skillName"
$hostSkills = Join-Path (Get-Location).Path '.agents/skills'
$dst = Join-Path $hostSkills $skillName
if (Test-Path -LiteralPath $dst) { throw 'Existing copy: compare before replacing' }
New-Item -ItemType Directory -Force -Path $hostSkills | Out-Null
Copy-Item -LiteralPath $src -Destination $dst -Recurse
if (!(Test-Path -LiteralPath (Join-Path $dst 'SKILL.md') -PathType Leaf)) { throw 'Missing SKILL.md' }

function Get-SkillDigests($root) {
    Get-ChildItem -LiteralPath $root -Recurse -File -Force | ForEach-Object {
        [pscustomobject]@{
            Path = [IO.Path]::GetRelativePath($root, $_.FullName)
            SHA256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
        }
    }
}
$diff = @(Compare-Object @(Get-SkillDigests $src) @(Get-SkillDigests $dst) -Property Path,SHA256)
if ($diff.Count) { $diff; throw 'Skill copy differs from source' }
```

Record file existence, host discovery, session loading and task activation separately. Equal SHA-256 proves only byte identity. The Skill list proves discovery. Loading evidence comes from the runtime UI/log's Skill call and actual entry/reference reads. For a first check, give the production executor a media-free, read-only preflight and ask for applicable stage, cited standards and needed authorization. Check that output follows the Skill's gates before recording activation. States lacking evidence are UNVERIFIED.
