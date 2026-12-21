# Azimjon Yusupov

**AI engineer.** I build LLM applications that answer from real data, and computer-vision tools that run on ordinary hardware.
Python · FastAPI · PyTorch · DuckDB / PostgreSQL · Docker · Linux

[Website](https://zimi.uz/) · [LinkedIn](https://linkedin.com/in/zimidev) · [Telegram](https://t.me/zimidev) · [Email](mailto:zimidevs@gmail.com) · [LeetCode](https://leetcode.com/u/zimi_dev/)

---

### What I work on

- **Grounded LLM systems.** Text-to-SQL over real registries: the model proposes a query, code validates it and runs it read-only, and every figure in the answer comes from the returned rows, with the SQL and evidence shown to the user.
- **Applied computer vision.** Real-time detection on a CPU, and in the browser with ONNX Runtime Web, where video never leaves the device. Transfer learning with untouched test sets and written-down limitations.
- **Backend for real operations.** FastAPI and PostgreSQL services, Docker deployments, and an ERP / LMS for an education centre (private).

### Featured projects

| Project | What it shows | Stack |
| --- | --- | --- |
| [**UZEX AI**](https://github.com/zimiDev/uzex-ai) | Ask questions in Uzbek or English about Uzbekistan's commodity exchange deal registry. Validated read-only SQL, answers filled from query results, CSV evidence export, 260+ offline tests with a fake LLM. Team project with [Bexzod Axmadjonov](https://github.com/bekhzodakhmadjonov). | FastAPI · DuckDB · Gemini · Docker |
| [**YOLOv8 Webcam**](https://github.com/zimiDev/yolo-webcam) · [live demo](https://zimidev.github.io/yolo-webcam/) | Real-time object detection, about 15 FPS on a laptop CPU. The web version runs the model on the visitor's device with WebAssembly or WebGPU. | YOLOv8 · ONNX Runtime Web · OpenCV |
| [**Bird vs Forest**](https://github.com/zimiDev/bird-vs-forest) | End-to-end image classifier: sampling, cleaning and de-duplication, a 70/15/15 split, 60/60 on the held-out test set, a confusion matrix and its known failure mode. | PyTorch · fastai · Hugging Face Datasets · Gradio |
| [**BFS & DFS Lab**](https://github.com/zimiDev/bfs_and_dfs_visualization) · [live demo](https://zimidev.github.io/bfs_and_dfs_visualization/) | Step-by-step search visualizer with a grid editor and tests that check BFS against an independent shortest-path count. | JavaScript |

### How I build

- **The model proposes, the code verifies.** LLM output is checked before it touches data or reaches the user.
- **Tests run without an API key.** Offline fakes keep CI fast, free and deterministic.
- **Honest evaluation.** Held-out data, counts next to percentages, and a Limitations section in every README.
- **Reproducible.** Pinned dependencies, fixed seeds, and setup steps that work from a clean clone.

### Now

Studying at PDP University, sharpening backend skills with Go, and solving algorithm problems on [LeetCode](https://leetcode.com/u/zimi_dev/). [42.uz Express Algorithm certificate](./assets/cert_42uz.jpg).
