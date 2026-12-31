<a id="installation-and-verification"></a>
# 安装与复验

> [English](../21-install-and-verify.md) | 简体中文（完整译本；英文为唯一规范源）

<a id="python-versions"></a>
## Python 版本

最低支持版本为 Python 3.10。v0.2.0 对应的 [GitHub Actions 运行 52284252115](https://github.com/jaddele/AI-Video-Workflow/actions/runs/52284252115) 在 Ubuntu 24.04 和 Windows Server 2022 上分别通过 Python 3.10、3.11、3.14 的测试，共六项作业。Python 3.12、3.13 不在该矩阵中。运行命令应使用 Python 3，Unix 系统通常用 `python3`。下文以 `python` 代表已选的解释器。

Python 负责配置、时基、验证和调用媒体进程。FFmpeg 与 ffprobe 是两个外部命令，与 Python 独立安装。Python 包或虚拟环境不会提供这两个二进制。工程需要它们生成或校验媒体、运行 Timeline 全套集成测试和 v1/v2 合成示例。缺少媒体工具时，Workflow 测试、公开文档和独立的 Markdown/Schema 审查仍可运行。精确字节复验需固定 FFmpeg 的版本、构建与参数。

## Windows

在 [FFmpeg 下载页](https://ffmpeg.org/download.html) 的 Windows 区进入 [Gyan 构建](https://www.gyan.dev/ffmpeg/builds/)，下载 `ffmpeg-release-essentials.zip` 并在下载目录打开 PowerShell。以下步骤解压到新目录，并在当前终端启用两个工具。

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

需要长期使用时，可把同一个 `bin` 目录添加到 Windows 用户 PATH，然后新开终端。使用旧基线时，应取得当时的构建并验证完整版本，当前下载版本不保证相同。

普通权限下，创建测试用的文件或目录符号链接可能报 `WinError 1314`，表示当前进程缺少创建符号链接所需的权限。相关 Timeline 用例调用 `skipTest`，跳过的方法或子测试不计入 PASS。若系统已启用 Windows 开发者模式，或终端具备创建符号链接的权限，可重跑 `python -B tools/ci_tests.py timeline`，以输出中的跳过记录确认实际覆盖范围。参见 [Python 符号链接权限说明](https://docs.python.org/3.14/library/os.html#os.symlink)。

## Linux

Debian 或 Ubuntu 用发行版包管理器安装。Ubuntu 24.04 如查不到 `ffmpeg`，请检查该系统是否启用了 Universe 软件源。包使用管理员权限安装。[Ubuntu 软件包](https://packages.ubuntu.com/noble/ffmpeg)

```sh
sudo apt update
sudo apt install ffmpeg
python3 --version
ffmpeg -version
ffprobe -version
```

## macOS

已安装 Homebrew 时，可以按其提供的公式安装。先按 Homebrew 安装器说明设置 shell 环境，再执行以下命令。[Homebrew FFmpeg 公式](https://formulae.brew.sh/formula/ffmpeg)

```sh
brew install ffmpeg
python3 --version
ffmpeg -version
ffprobe -version
```

依赖就绪后，从仓库根运行 `python -B tools/ci_tests.py workflow` 和 `python -B tools/ci_tests.py timeline`。安装步骤依据官方资料整理。托管 CI 覆盖 Ubuntu 和 Windows。macOS 安装与运行尚未取得同等复验证据。

<a id="skill-installation-discovery-and-activation"></a>
## Skill 的安装、发现与激活

从本仓库根目录操作。安装 [Video Workflow](../../skills/video-workflow/SKILL.md) 或 [Video Reverse Analysis](../../skills/video-reverse-analysis/SKILL.md) 时复制完整的同名 Skill 目录，保留 `SKILL.md` 与所有相对引用。逆向分析的 `references/` 随目录复制。宿主实际加载各目录的 `SKILL.md`。[Video Workflow 中文译本](../../skills/video-workflow/SKILL.zh-CN.md) 与 [Video Reverse Analysis 中文译本](../../skills/video-reverse-analysis/SKILL.zh-CN.md) 仅供阅读，不作为独立 Skill 注册或执行入口。制作 Skill 涉及仓库公开文档和模板，执行时要能定位本仓库根。

| 宿主 | 项目安装示例 | 发现证据与显式调用 |
| --- | --- | --- |
| Codex CLI 或支持此机制的宿主 | 仓库根下 .agents/skills/video-workflow/ | 从仓库根启动，使用 /skills 或技能选择器查找，再显式选择或用 $video-workflow 调用。 |
| Claude Code | 仓库根下 .claude/skills/video-workflow/ | 从同一仓库启动，确认出现 /video-workflow，再用该命令调用。 |
| 其他平台 | 使用该宿主公开文档指定的位置或导入方式 | 用该平台的技能列表、运行回执或显式导入。也可提供本仓库 SKILL.md 路径，按手工流程执行。 |

平台路径以其自身文档为准。[OpenAI Skill 指南](https://learn.chatgpt.com/docs/build-skills) · [Claude Code Skill 指南](https://code.claude.com/docs/en/skills)

以下为 PowerShell 中的项目安装示例。把 `$hostSkills` 换成相应宿主的目录。若安装位置已有版本，先比较来源和摘要。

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

分别记录文件存在、宿主已发现、会话已加载、任务已激活。SHA-256 一致只证明文件字节一致。技能列表证明发现。加载以运行界面或日志里的技能调用、实际读取入口及引用为依据。首次可交给制作执行者一项无媒体、无写入的预检，要求指出适用阶段、引用的规范和所需授权。核对输出实际遵循该 Skill 的阶段门，再记录激活。缺少证据的状态记为 UNVERIFIED。
