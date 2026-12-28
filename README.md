<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/profile-v4/hero-dark.png"><img src="./assets/profile-v4/hero-light.png" width="100%" alt="Dithered drawing of a hooded developer typing, framed by a window labelled zimidev"></picture>

<h1 align="center">Assalomu alaykum 👋 I'm Azimjon Yusupov</h1>
<h3 align="center">Software & AI Engineer · Tashkent, Uzbekistan</h3>
<p align="center">I build AI systems people can open and use: a multi-agent simulation lab,<br>object detection that runs entirely in the browser, and the business software behind an education company.</p>
<p align="center"><b><a href="https://zimi.uz/">Portfolio</a></b> · <b><a href="https://zimi.uz/cv/Azimjon_Yusupov_ML_AI_Engineer_CV.pdf">CV</a></b> · <b><a href="https://linkedin.com/in/zimidev">LinkedIn</a></b> · <b><a href="https://t.me/zimidev">Telegram</a></b></p>

<table>
<tr>
<td align="center" width="25%"><h3>1,500</h3>object classes detected<br>inside a browser tab</td>
<td align="center" width="25%"><h3>5</h3>LLM provider modes<br>in SociMorrow</td>
<td align="center" width="25%"><h3>6</h3>pull requests merged into<br>other people's projects</td>
<td align="center" width="25%"><h3>100+</h3>LeetCode problems<br>solved</td>
</tr>
</table>

<h2 align="center">⭐ Flagship: SociMorrow</h2>

<a href="https://zimidev.github.io/socimorrow/"><img src="./assets/profile-v4/socimorrow-v1-results.jpg" width="100%" alt="SociMorrow v1 browser demo: simulated strategy comparison chart"></a>

**An open-source decision lab.** Describe a decision, generate a synthetic population, and run competing strategies on a simulated social network to see how each one plays out.

- **Simulation engine:** event-driven and seeded, with four network types, opinion influence, interventions, checkpoints, and pause and resume.
- **Decision Tournament:** ranks strategies by weighted score and TOPSIS, with bootstrap rank stability, downside risk and 95% confidence intervals.
- **Any model, or none:** runs offline by default, with adapters for OpenAI-compatible APIs, Anthropic, Gemini and Ollama, each under call, token and cost budgets.
- **Reports you can check:** every claim cites the run and metric behind it.

`Python` `Flask` `Vue` `SQLite` `Docker` `Playwright`

**[▶ Try it in your browser](https://zimidev.github.io/socimorrow/)** · [Source](https://github.com/zimiDev/socimorrow) · [v1.0 release](https://github.com/zimiDev/socimorrow/releases/tag/v1.0.0) · [CI](https://github.com/zimiDev/socimorrow/actions)

<sub>A tool for exploring scenarios, not for forecasting real opinion. Began as a fork of MiroFish; v1 adds its own engine and Decision Lab.</sub>

<h2 align="center">💼 Engineering Experience</h2>

### Education management platform (ERP/LMS)

I work on the system an education company uses to run its branches, from a student's registration to the monthly accounts. **FastAPI, PostgreSQL and React.**

| Area | What I work on |
|---|---|
| 💳 **Money** | Billing, partial payments, refunds, debts and monthly reports, where a wrong rule means a wrong balance |
| 🔐 **Access** | Permissions by role and by branch, enforced on the backend |
| 🗄️ **Data** | Schema design and database migrations |
| ✅ **Reliability** | Automated tests for billing and role workflows, in containerized environments |

The production code is private. The [case study](./docs/education-management-case-study.md) explains the problem and the engineering approach.

<h2 align="center">🧩 More Projects</h2>

<table>
<tr>
<td width="50%" valign="top"><a href="https://zimidev.github.io/yolo-webcam/"><img src="./assets/profile-v4/yolo.png" width="100%" alt="Two people detected in a street photo"></a><br><b><a href="https://github.com/zimiDev/yolo-webcam">YOLO Webcam</a></b><br>Point a camera and see what it finds. YOLOv8 and YOLO-World run on your own device through ONNX Runtime Web, so video never leaves it. Fast mode covers 80 classes, Full mode 1,500.<br><br><code>YOLOv8</code> <code>ONNX</code> <code>WebAssembly</code><br><b><a href="https://zimidev.github.io/yolo-webcam/">▶ Live demo</a></b> · <a href="https://github.com/zimiDev/yolo-webcam#-speed">Benchmarks</a> · <a href="https://github.com/zimiDev/yolo-webcam/actions">CI</a></td>
<td width="50%" valign="top"><a href="https://zimidev.github.io/bfs_and_dfs_visualization/"><img src="./assets/profile-v4/bfs.png" width="100%" alt="BFS and DFS solving the same maze side by side"></a><br><b><a href="https://github.com/zimiDev/bfs_and_dfs_visualization">BFS &amp; DFS Lab</a></b><br>Draw a maze and watch both algorithms solve it side by side, step by step, with the live queue and stack. Written with no dependencies.<br><br><code>JavaScript</code> <code>Algorithms</code><br><b><a href="https://zimidev.github.io/bfs_and_dfs_visualization/">▶ Live demo</a></b> · <a href="https://github.com/zimiDev/bfs_and_dfs_visualization/actions">CI</a></td>
</tr>
</table>

**⚡ [Inference Gateway](https://github.com/zimiDev/inference-gateway)** · A gateway that keeps a model server responsive under overload. It limits concurrency and queue length, enforces a deadline on every request, returns `429` instead of stalling, and reports p50/p95 latency. Built with the Python standard library alone and tested with a real local language model. [CI](https://github.com/zimiDev/inference-gateway/actions)

**🐦 [Bird vs Forest](https://github.com/zimiDev/bird-vs-forest)** · An image classifier taken from dataset to Gradio demo, using ResNet-18 transfer learning with PyTorch and fastai. It got all 60 held-out images right on a small, deliberately simple task. [Demo guide](https://github.com/zimiDev/bird-vs-forest#-demo) · [CI](https://github.com/zimiDev/bird-vs-forest/actions)

<h2 align="center">🌍 Open Source</h2>

Pull requests merged into other maintainers' projects:

| Project | What changed |
|---|---|
| [prd-maker #105](https://github.com/jcmaker/prd-maker/pull/105) | Detects more hidden Unicode characters, with regression tests |
| [AppSec Research Library #9](https://github.com/cyberazy/appsec-research-library/pull/9) | Restores keyboard focus after pagination; the maintainer confirmed it with a screen reader |
| [HTTP Release Gate #18](https://github.com/ppsudipta/HTTP-Release-Gate/pull/18) | Tests complete and interrupted chunked HTTP responses |
| [WinHarbor #40](https://github.com/AtsukiMC/WinHarbor/pull/40) | Extends the bilingual compatibility catalog, shipped in [v3.6.2](https://github.com/AtsukiMC/WinHarbor/releases/tag/v3.6.2) |
| [Tabularis CockroachDB #206](https://github.com/TabularisDB/tabularis-cockroachdb-plugin/pull/206) | Aligns the capability docs with the implementation |
| [iEvolve #202](https://github.com/mxsm/iEvolve/pull/202) | Corrects the docs on desktop window capabilities |

<sub>AI-assisted; each pull request documents how it was verified. <a href="https://github.com/pulls?q=is%3Apr+author%3AzimiDev+-user%3AzimiDev">See all external pull requests</a></sub>

<h2 align="center">🚀 About Me</h2>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/profile-v4/about-dark.png"><img src="./assets/profile-v4/about-light.png" align="right" width="44%" alt="Dithered drawing of an old computer surrounded by stacks of books"></picture>

I study **AI Solutions & Applications** at **PDP University** in Tashkent, and I build alongside my studies.

I like the part where a model or an algorithm becomes something people can open and try. That's why most of my projects come with a live demo.

- 🔭 **Building:** SociMorrow and education software
- 🌱 **Learning:** Go
- 🧠 **Practising:** algorithms on [LeetCode](https://leetcode.com/u/zimidev/)
- 📜 **Certificate:** [Express Algorithm](./assets/cert_42uz.jpg), 42.uz

<br clear="both">

<h2 align="center">💻 Tech Stack</h2>

<table align="center">
<tr><td><b>Backend</b></td><td><img src="./assets/profile-v4/icons/python.png" width="44" height="44" alt="Python"> <img src="./assets/profile-v4/icons/fastapi.png" width="44" height="44" alt="FastAPI"> <img src="./assets/profile-v4/icons/postgresql.png" width="44" height="44" alt="PostgreSQL"></td></tr>
<tr><td><b>AI &amp; Vision</b></td><td><img src="./assets/profile-v4/icons/pytorch.png" width="44" height="44" alt="PyTorch"> <img src="./assets/profile-v4/icons/onnx.png" width="44" height="44" alt="ONNX"> <img src="./assets/profile-v4/icons/opencv.png" width="44" height="44" alt="OpenCV"></td></tr>
<tr><td><b>Tools</b></td><td><img src="./assets/profile-v4/icons/docker.png" width="44" height="44" alt="Docker"> <img src="./assets/profile-v4/icons/linux.png" width="44" height="44" alt="Linux"> <img src="./assets/profile-v4/icons/git.png" width="44" height="44" alt="Git"></td></tr>
<tr><td><b>Learning</b></td><td><img src="./assets/profile-v4/icons/go.png" width="44" height="44" alt="Go"></td></tr>
</table>

<h2 align="center">📊 GitHub Stats</h2>

<p align="center"><img src="./assets/profile-v4/streak.svg" width="66%" alt="Contributions in the last year, current streak and longest streak"></p>
<p align="center"><sub>Automated snapshot · <a href="https://github.com/zimiDev?tab=overview">Live contribution calendar</a></sub></p>

<h2 align="center">🤝 Let's Talk</h2>

<p align="center">Have a project, a role or an idea? Write to me.</p>

<p align="center">
<a href="https://zimi.uz/"><img src="./assets/profile-v4/icons/website.png" width="52" height="52" alt="Website"></a>&nbsp;
<a href="https://linkedin.com/in/zimidev"><img src="./assets/profile-v4/icons/linkedin.png" width="52" height="52" alt="LinkedIn"></a>&nbsp;
<a href="https://t.me/zimidev"><img src="./assets/profile-v4/icons/telegram.png" width="52" height="52" alt="Telegram"></a>&nbsp;
<a href="mailto:zimidevs@gmail.com"><img src="./assets/profile-v4/icons/gmail.png" width="52" height="52" alt="Email"></a>&nbsp;
<a href="https://leetcode.com/u/zimidev/"><img src="./assets/profile-v4/icons/leetcode.png" width="52" height="52" alt="LeetCode"></a>&nbsp;
</p>
