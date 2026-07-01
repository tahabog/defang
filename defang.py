#!/usr/bin/env python3
import sys
import re
import argparse

VERSION = "2.0.0"

def defang(text):
    """Convert http:// to hxxp:// and all dots to [.]"""
    text = re.sub(r'http://', 'hxxp://', text, flags=re.IGNORECASE)
    text = re.sub(r'https://', 'hxxps://', text, flags=re.IGNORECASE)
    text = re.sub(r'\.', '[.]', text)
    return text

def refang(text):
    """Convert hxxp:// to http:// and [.] to ."""
    text = re.sub(r'hxxp://', 'http://', text, flags=re.IGNORECASE)
    text = re.sub(r'hxxps://', 'https://', text, flags=re.IGNORECASE)
    text = re.sub(r'\[\.\]', '.', text)
    return text

def auto_convert(text):
    """Auto-detect if text is defanged or not and convert accordingly"""
    if 'hxxp' in text.lower() or '[.]' in text:
        return refang(text)
    else:
        return defang(text)

def main():
    parser = argparse.ArgumentParser(
        description="Defang/Refang URLs, IPs, and domains for safe sharing",
        epilog=f"Version {VERSION}"
    )
    parser.add_argument("input", nargs="?", help="Text to process")
    parser.add_argument("-r", "--refang", action="store_true", 
                        help="Restore defanged text to original")
    parser.add_argument("-a", "--auto", action="store_true",
                        help="Auto-detect and convert (defang if raw, refang if defanged)")
    parser.add_argument("-c", "--clip", action="store_true",
                        help="Copy result to clipboard (requires pyperclip)")
    parser.add_argument("-f", "--file", help="Process a file line by line")
    parser.add_argument("--version", action="version", version=f"defang {VERSION}")
    
    args = parser.parse_args()
    
    # Handle file input
    if args.file:
        try:
            with open(args.file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    if args.auto:
                        print(auto_convert(line))
                    elif args.refang:
                        print(refang(line))
                    else:
                        print(defang(line))
        except FileNotFoundError:
            print(f"❌ File not found: {args.file}")
            sys.exit(1)
        return
    
    # Handle text input
    if not args.input:
        print("❌ No input provided.")
        print("Usage: defang http://evil.com")
        print("       defang -r hxxp://evil[.]com")
        print("       defang -a http://evil.com   (auto-detects)")
        print("       defang -c http://evil.com   (copy to clipboard)")
        print("       defang -f urls.txt")
        sys.exit(1)
    
    # Process the input
    if args.auto:
        result = auto_convert(args.input)
    elif args.refang:
        result = refang(args.input)
    else:
        result = defang(args.input)
    
    # Copy to clipboard if requested
    if args.clip:
        try:
            import pyperclip
            pyperclip.copy(result)
            print(f"✅ Copied to clipboard: {result}")
        except ImportError:
            print(f"⚠️  pyperclip not installed. Install with: pip install pyperclip")
            print(f"Result: {result}")
    else:
        print(result)

if __name__ == "__main__":
    main()
