# defang – Safe sharing for URLs, IPs, and domains

When sharing malicious URLs or IPs, you need to make them **unclickable** to prevent accidental access. `defang` instantly converts them to a safe format and back when needed.

## Features

- ✅ Defang URLs: `http://evil.com` → `hxxp://evil[.]com`
- ✅ Refang: `hxxp://evil[.]com` → `http://evil.com`
- ✅ Auto-detect: converts either way automatically (`-a`)
- ✅ Clipboard support: copy result directly (`-c`)
- ✅ File processing: handle entire lists (`-f`)
- ✅ Supports both HTTP and HTTPS
- ✅ Works with IPs: `192.168.1.1` → `192[.]168[.]1[.]1`

## Installation

```bash
git clone https://github.com/tahabog/defang.git
cd defang
pip install pyperclip  # optional, for clipboard support
```

Add aliases (or add to .bashrc/.zshrc):
```bash
alias defang="python3 ~/Desktop/defang/defang.py"
```

## Usage

| Command | Output |
|---------|--------|
| `defang http://bad.com` | `hxxp://bad[.]com` |
| `defang -r hxxp://bad[.]com` | `http://bad.com` |
| `defang -a http://bad.com` | `hxxp://bad[.]com` (auto detects) |
| `defang -a hxxp://bad[.]com` | `http://bad.com` |
| `defang -c http://bad.com` | Copies result to clipboard |
| `defang -f urls.txt` | Processes entire file |

## Why it's overlooked

Security analysts manually defang URLs by typing `hxxp` and adding `[.]`. It's tedious and easy to miss. `defang` automates it in seconds.

## License

MIT – use it freely.
