<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/profile-v4/hero-dark.png"><img src="./assets/profile-v4/hero-light.png" width="100%" alt="Dithered drawing of a hooded developer typing, framed by a window labelled zimidev"></picture>

<h1>Assalomu alaykum, I'm Azimjon Yusupov</h1>

**Software & AI engineer in Tashkent.** I build AI systems people can open and use: a multi-agent simulation lab, object detection that runs entirely in the browser, and the business software behind an education company.

**[Portfolio](https://zimi.uz/)** · **[CV](https://zimi.uz/cv/Azimjon_Yusupov_ML_AI_Engineer_CV.pdf)** · **[LinkedIn](https://linkedin.com/in/zimidev)** · **[Telegram](https://t.me/zimidev)**

<img src="./assets/profile-v5/numbers.svg" width="100%" alt="1,500 object classes detected in a browser tab, 6 pull requests merged into other projects, 100+ LeetCode problems solved">

<h2><img src="./assets/profile-v5/h-projects.svg" height="30" alt="Projects"></h2>

<a href="https://zimidev.github.io/socimorrow/"><img src="./assets/profile-v4/socimorrow-v1-results.jpg" width="100%" alt="SociMorrow browser demo: three pricing strategies compared over time"></a>

### [SociMorrow](https://github.com/zimiDev/socimorrow)

An open-source decision lab. Describe a decision, generate a synthetic population, and run competing strategies on a simulated social network to see how each one plays out.

- **Its own simulation engine:** event-driven and seeded, with four network types, opinion influence, interventions and checkpoints.
- **Decision Tournament:** ranks strategies by weighted score and TOPSIS, with rank stability, downside risk and 95% confidence intervals.
- **Any model, or none:** offline by default, with adapters for OpenAI-compatible APIs, Anthropic, Gemini and Ollama under call, token and cost budgets.
- **Reports you can check:** every claim cites the run and metric behind it.

**[Try it in your browser](https://zimidev.github.io/socimorrow/)** · [v1.0 release](https://github.com/zimiDev/socimorrow/releases/tag/v1.0.0) · [CI](https://github.com/zimiDev/socimorrow/actions)

<sub>For exploring scenarios, not for forecasting real opinion. Began as a fork of MiroFish; v1 adds its own engine and Decision Lab.</sub>

<br>

<a href="https://zimidev.github.io/yolo-webcam/"><img src="./assets/profile-v4/yolo.png" align="left" width="46%" alt="Two people detected in a street photo"></a>

### [YOLO Webcam](https://github.com/zimiDev/yolo-webcam)

Point a camera and see what it finds. YOLOv8 and YOLO-World run on your own device through ONNX Runtime Web, so video never leaves it. Fast mode covers 80 classes, Full mode 1,500.

**[Live demo](https://zimidev.github.io/yolo-webcam/)** · [Benchmarks](https://github.com/zimiDev/yolo-webcam#-speed) · [CI](https://github.com/zimiDev/yolo-webcam/actions)

<br clear="both"><br>

<a href="https://github.com/zimiDev/inference-gateway"><img src="./assets/profile-v5/gateway.svg" align="left" width="46%" alt="Overload test: of 300 requests, 24 were served and 276 were refused with HTTP 429"></a>

### [Inference Gateway](https://github.com/zimiDev/inference-gateway)

Keeps a model server responsive under overload. It caps concurrency and queue length, puts a deadline on every request, and refuses extra work at once instead of stalling. Python standard library only.

**[Benchmark](https://github.com/zimiDev/inference-gateway#reproducible-local-http-benchmark)** · [CI](https://github.com/zimiDev/inference-gateway/actions)

<br clear="both"><br>

<a href="https://zimidev.github.io/bfs_and_dfs_visualization/"><img src="./assets/profile-v4/bfs.png" align="left" width="46%" alt="BFS and DFS solving the same maze side by side"></a>

### [BFS & DFS Lab](https://github.com/zimiDev/bfs_and_dfs_visualization)

Draw a maze and watch both algorithms solve it side by side, step by step, with the live queue and stack. Written with no dependencies.

**[Live demo](https://zimidev.github.io/bfs_and_dfs_visualization/)** · [CI](https://github.com/zimiDev/bfs_and_dfs_visualization/actions)

<br clear="both"><br>

<a href="https://github.com/zimiDev/bird-vs-forest"><img src="./assets/profile-v5/bird.svg" align="left" width="46%" alt="60 of 60 held-out test images classified correctly"></a>

### [Bird vs Forest](https://github.com/zimiDev/bird-vs-forest)

An image classifier taken from dataset to Gradio demo, using ResNet-18 transfer learning with PyTorch and fastai. A small, deliberately simple task.

**[Demo guide](https://github.com/zimiDev/bird-vs-forest#-demo)** · [CI](https://github.com/zimiDev/bird-vs-forest/actions)

<br clear="both">

<h2><img src="./assets/profile-v5/h-experience.svg" height="30" alt="Experience"></h2>

### Education management platform (ERP/LMS)

I work on the system an education company uses to run its branches, from a student's registration to the monthly accounts, with **FastAPI, PostgreSQL and React**.

- **Money:** billing, partial payments, refunds, debts and monthly reports, where a wrong rule means a wrong balance.
- **Access:** permissions by role and by branch, enforced on the backend.
- **Data:** schema design and database migrations.
- **Reliability:** automated tests for billing and role workflows, in containerized environments.

The production code is private. The [case study](./docs/education-management-case-study.md) explains the problem and the engineering approach.

<h2><img src="./assets/profile-v5/h-open-source.svg" height="30" alt="Open source"></h2>

Pull requests merged into other maintainers' projects:

- [prd-maker #105](https://github.com/jcmaker/prd-maker/pull/105) detects more hidden Unicode characters, with regression tests.
- [AppSec Research Library #9](https://github.com/cyberazy/appsec-research-library/pull/9) restores keyboard focus after pagination. The maintainer confirmed it with a screen reader.
- [HTTP Release Gate #18](https://github.com/ppsudipta/HTTP-Release-Gate/pull/18) tests complete and interrupted chunked HTTP responses.
- [WinHarbor #40](https://github.com/AtsukiMC/WinHarbor/pull/40) extends the bilingual compatibility catalog, shipped in [v3.6.2](https://github.com/AtsukiMC/WinHarbor/releases/tag/v3.6.2).
- [Tabularis CockroachDB #206](https://github.com/TabularisDB/tabularis-cockroachdb-plugin/pull/206) and [iEvolve #202](https://github.com/mxsm/iEvolve/pull/202) bring the docs in line with the implementation.

<sub>AI-assisted; each pull request documents how it was verified. <a href="https://github.com/pulls?q=is%3Apr+author%3AzimiDev+-user%3AzimiDev">See all external pull requests</a></sub>

<h2><img src="./assets/profile-v5/h-about.svg" height="30" alt="About"></h2>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/profile-v4/about-dark.png"><img src="./assets/profile-v4/about-light.png" align="right" width="44%" alt="Dithered drawing of an old computer surrounded by stacks of books"></picture>

I study **AI Solutions & Applications** at **PDP University** in Tashkent, and I build alongside my studies.

I like the part where a model or an algorithm becomes something people can open and try. That's why most of my projects come with a live demo.

I'm learning **Go** now, practising algorithms on [LeetCode](https://leetcode.com/u/zimidev/), and hold an [Express Algorithm certificate](./assets/cert_42uz.jpg) from 42.uz.

<br clear="both">

<h2><img src="./assets/profile-v5/h-stack.svg" height="30" alt="Stack"></h2>

<p><img src="./assets/profile-v4/icons/python.png" width="48" height="48" alt="Python"> <img src="./assets/profile-v4/icons/fastapi.png" width="48" height="48" alt="FastAPI"> <img src="./assets/profile-v4/icons/postgresql.png" width="48" height="48" alt="PostgreSQL"> <img src="./assets/profile-v4/icons/pytorch.png" width="48" height="48" alt="PyTorch"> <img src="./assets/profile-v4/icons/onnx.png" width="48" height="48" alt="ONNX"> <img src="./assets/profile-v4/icons/opencv.png" width="48" height="48" alt="OpenCV"> <img src="./assets/profile-v4/icons/docker.png" width="48" height="48" alt="Docker"> <img src="./assets/profile-v4/icons/linux.png" width="48" height="48" alt="Linux"> <img src="./assets/profile-v4/icons/git.png" width="48" height="48" alt="Git"> <img src="./assets/profile-v4/icons/go.png" width="48" height="48" alt="Go"></p>

<h2><img src="./assets/profile-v5/h-activity.svg" height="30" alt="Activity"></h2>

<img src="./assets/profile-v4/streak.svg" width="66%" alt="Contributions in the last year, current streak and longest streak">

<h2><img src="./assets/profile-v5/h-contact.svg" height="30" alt="Contact"></h2>

Have a project, a role or an idea? Write to me.

<p><a href="https://zimi.uz/"><img src="./assets/profile-v4/icons/website.png" width="48" height="48" alt="Website"></a> <a href="https://linkedin.com/in/zimidev"><img src="./assets/profile-v4/icons/linkedin.png" width="48" height="48" alt="LinkedIn"></a> <a href="https://t.me/zimidev"><img src="./assets/profile-v4/icons/telegram.png" width="48" height="48" alt="Telegram"></a> <a href="mailto:zimidevs@gmail.com"><img src="./assets/profile-v4/icons/gmail.png" width="48" height="48" alt="Email"></a> <a href="https://leetcode.com/u/zimidev/"><img src="./assets/profile-v4/icons/leetcode.png" width="48" height="48" alt="LeetCode"></a></p>
