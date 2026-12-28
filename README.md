# Azimjon Yusupov

**Software & AI engineer in Tashkent.** I build AI systems people can open and use, and the business software behind an education company. I study AI Solutions & Applications at PDP University.

[Portfolio](https://zimi.uz/) · [CV](https://zimi.uz/cv/Azimjon_Yusupov_ML_AI_Engineer_CV.pdf) · [LinkedIn](https://linkedin.com/in/zimidev) · [Telegram](https://t.me/zimidev) · [Email](mailto:zimidevs@gmail.com)

## Projects

### SociMorrow

A decision lab that compares strategies on a simulated crowd, over many repeated runs.

<a href="https://zimidev.github.io/socimorrow/"><img src="./assets/projects/socimorrow.webp" width="100%" alt="SociMorrow browser demo, experiment setup screen"></a>

- Seeded simulation engine with four network types, opinion influence and interventions
- Decision Tournament that ranks strategies with confidence intervals, rank stability and downside risk
- Runs offline, or with OpenAI-compatible, Anthropic, Gemini and Ollama models under a cost budget

**[Open the demo](https://zimidev.github.io/socimorrow/)** · [Code](https://github.com/zimiDev/socimorrow) · [v1.0 release](https://github.com/zimiDev/socimorrow/releases/tag/v1.0.0)

<sub>For exploring scenarios, not forecasting opinion. Began as a fork of MiroFish; v1 adds its own engine.</sub>

### YOLO Webcam

Object detection that runs entirely in the browser, with up to 1,500 classes. Video never leaves the device.

<a href="https://zimidev.github.io/yolo-webcam/"><img src="./assets/projects/yolo-webcam.webp" width="100%" alt="YOLO Webcam app with detected people and model settings"></a>

**[Open the demo](https://zimidev.github.io/yolo-webcam/)** · [Code](https://github.com/zimiDev/yolo-webcam) · [Benchmarks](https://github.com/zimiDev/yolo-webcam#-speed)

### BFS & DFS Lab

Two search algorithms solving the same maze side by side, with the live queue and stack.

<a href="https://zimidev.github.io/bfs_and_dfs_visualization/"><img src="./assets/projects/bfs-dfs.webp" width="100%" alt="BFS and DFS finding different routes through the same maze"></a>

**[Open the demo](https://zimidev.github.io/bfs_and_dfs_visualization/)** · [Code](https://github.com/zimiDev/bfs_and_dfs_visualization)

### Inference Gateway

Keeps a model server responsive under overload. It caps concurrency and queue length, puts a deadline on every request, and refuses extra work at once instead of stalling. Written with the Python standard library and tested with a real local language model.

[Code](https://github.com/zimiDev/inference-gateway) · [Benchmark](https://github.com/zimiDev/inference-gateway#reproducible-local-http-benchmark)

## Experience

**Education management platform (ERP/LMS)**

I work on the system an education company uses to run its branches, from student registration to monthly accounts. My work covers billing, refunds and debts, permissions by role and branch, database migrations, and automated tests. Built with FastAPI, PostgreSQL and React. The code is private; there is a [case study](./docs/education-management-case-study.md).

## Open source

Merged into other maintainers' projects:

- [prd-maker](https://github.com/jcmaker/prd-maker/pull/105): detection of more hidden Unicode characters
- [AppSec Research Library](https://github.com/cyberazy/appsec-research-library/pull/9): keyboard focus after pagination
- [HTTP Release Gate](https://github.com/ppsudipta/HTTP-Release-Gate/pull/18): tests for chunked HTTP responses
- [WinHarbor](https://github.com/AtsukiMC/WinHarbor/pull/40): compatibility catalog, shipped in v3.6.2

<sub>AI-assisted, with verification documented in each pull request. <a href="https://github.com/pulls?q=is%3Apr+author%3AzimiDev+-user%3AzimiDev">All pull requests</a></sub>

## Tools

Python, FastAPI, PostgreSQL, PyTorch, ONNX, OpenCV, Docker and Linux. Currently learning Go. 100+ problems solved on [LeetCode](https://leetcode.com/u/zimidev/).
