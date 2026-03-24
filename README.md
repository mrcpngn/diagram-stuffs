# 📊 Diagrams Stuffs

A simple repository for creating infrastructure diagrams using Python and the **Diagrams** library.

This setup is optimized for fast iteration, auto-reloading, and clean output management.

---

## 🚀 Requirements

- Python 3.8+
- Graphviz

---

## 📦 Installation

### 1. Install Graphviz

**Windows**
- Download: https://graphviz.org/download/
- Add to PATH

**Mac (Homebrew)**
```bash
brew install graphviz
```

**Ubuntu / Linux**
```bash
sudo apt update
sudo apt install graphviz
```

### 2. Install Python dependencies
```bash
pip install diagrams
```

## 📁 Project Structure
```bash
.
├── diagrams/
│   └── sample/
│       └── main.py
├── output/
│   └── web_service.png
└── README.md
```


## ▶️ How to Run

From the project root:
```bash
python diagrams/sample.py
```

## 🖼️ Output

All generated diagrams are saved in:
```bash
output/
```
Example:
```bash
output/web_service.png
```

## ⚙️ Auto-Run on Save (Recommended)

Install:
```
pip install watchdog
```

Run:
```bash
watchmedo shell-command \
  --patterns="*.py" \
  --command='python diagrams/sample.py' \
  --recursive .
```

## 📌 Notes
- Graphviz is required for rendering diagrams
- Output files are ignored in version control (add output/ to .gitignore)
- This repo is designed for fast iteration and simple workflows

## 📈 Future Improvements
- Add reusable diagram components
- Add multiple environment support (dev/stage/prod)
- Add CI-based diagram generation
