```
╔══════════════════════════════════════════════════════════════════╗
║              🌐  URL TO HTML FILE CONVERTER  🌐                ║
║                    v1.0 | Made with ❤️                         ║
╚══════════════════════════════════════════════════════════════════╝
```

<br>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.6+-blue?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Platform-Termux%20|%20Linux-green?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Version-1.0-orange?style=for-the-badge"/>
</p>

<p align="center">
  <b>⚡ Fast | 🔒 Secure | 🎨 Colorful CLI | 📄 Clean Export</b>
</p>

---

## 📋 Overview

A lightweight, terminal-based Python tool that fetches any webpage and saves it as a local HTML file. Built for developers, pentesters, and anyone who needs to quickly capture web content offline.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🌍 **Fast URL Fetch** | Quick HTTP requests with timeout handling |
| 📄 **Clean HTML Export** | Saves complete HTML source to local file |
| ⚡ **Instant Processing** | No dependencies, runs with Python stdlib |
| 🔒 **Secure Extraction** | User-Agent spoofing to avoid blocks |
| 🎨 **Colorful Terminal** | ANSI colored output for better UX |
| 📁 **Smart Filenames** | Auto-generates filenames from URLs |
| 🔄 **Loop Mode** | Convert multiple URLs in one session |
| ❌ **Error Handling** | Graceful HTTP/URL error management |

---

## 🚀 Quick Start

### Prerequisites

```bash
# Python 3.6+ required
python3 --version
```

### Installation

```bash
# Clone the repository
git clone https://github.com/aim914/url-to-html.git

# Navigate to directory
cd url-to-html

# Run the tool
python3 url_to_html.py
```

### One-Liner (Termux)

```bash
git clone https://github.com/aim914/url-to-html.git && cd url-to-html && python3 url_to_html.py
```

---

## 📖 Usage

### Interactive Mode

```
$ python3 url_to_html.py

╔════════════════════╗
   🌐 URL TO HTML FILE
╚════════════════════╝

🔗 Enter URL (or 'exit' to quit): https://example.com

📁 Enter output filename (default: example_com.html): my_page

⏳ Fetching https://example.com...
✅ Success! Page fetched and saved to: my_page.html (1256 bytes)
```

### Command Examples

```bash
# Fetch any website
🔗 Enter URL: google.com
📁 Output: google_com.html

# Fetch with HTTPS
🔗 Enter URL: https://github.com/aim914
📁 Output: github_com_aim914.html

# Exit the tool
🔗 Enter URL: exit
```

---

## 🛠️ Technical Details

| Component | Details |
|-----------|---------|
| **Language** | Python 3.6+ |
| **Dependencies** | None (stdlib only) |
| **Modules Used** | `urllib`, `re`, `os` |
| **Timeout** | 15 seconds per request |
| **User-Agent** | Chrome 115 (spoofed) |

---

## 📁 Project Structure

```
url-to-html/
├── 📄 url_to_html.py    # Main script
├── 📄 README.md         # Documentation
├── 📄 resources.txt     # Useful links & references
└── 📁 .git/            # Git repository
```

---

## 🔧 How It Works

```
┌─────────────────────────────────────────────────────────────┐
│                    WORKFLOW DIAGRAM                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  [User Input URL]                                           │
│         │                                                   │
│         ▼                                                   │
│  [Validate & Clean URL]                                     │
│         │                                                   │
│         ▼                                                   │
│  [Auto-generate Filename]                                   │
│         │                                                   │
│         ▼                                                   │
│  [HTTP Request with User-Agent]                             │
│         │                                                   │
│         ├──► Success ──► Save as .html ──► Done! ✅         │
│         │                                                   │
│         └──► Error ──► Display Error Message ❌             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚠️ Error Handling

| Error | Description | Solution |
|-------|-------------|----------|
| `HTTP Error 404` | Page not found | Check URL |
| `HTTP Error 403` | Access denied | Site may block scrapers |
| `HTTP Error 500` | Server error | Try again later |
| `URL Error` | Network issue | Check internet connection |
| `Timeout` | Request timed out | Try a different URL |

---

## 📝 Use Cases

- 📥 **Offline Browsing** - Save pages for later viewing
- 🔍 **Web Research** - Archive important pages
- 🛡️ **Pentesting** - Capture web app screenshots
- 📚 **Documentation** - Save reference pages
- 🧪 **Testing** - Quick HTML file generation

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**aim914**

- GitHub: [@aim914](https://github.com/aim914)
- Repository: [url-to-html](https://github.com/aim914/url-to-html)

---

<p align="center">
  <b>⭐ Star this repo if you find it useful! ⭐</b>
</p>

<p align="center">
  Made with ❤️ by <a href="https://github.com/aim914">aim914</a>
</p>
```
