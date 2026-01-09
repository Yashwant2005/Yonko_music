"""
Diagnostic script to check PyTgCalls requirements
"""

import asyncio
import subprocess
import sys
from pathlib import Path


def check_nodejs():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(
            ["node", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print(f"✓ Node.js is installed: {result.stdout.strip()}")
            return True
        else:
            print("✗ Node.js is not installed")
            return False
    except FileNotFoundError:
        print("✗ Node.js is not found in PATH")
        return False
    except Exception as e:
        print(f"✗ Error checking Node.js: {e}")
        return False


def check_ffmpeg():
    """Check if FFmpeg is installed"""
    try:
        result = subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            print(f"✓ FFmpeg is installed: {version_line}")
            return True
        else:
            print("✗ FFmpeg is not installed")
            return False
    except FileNotFoundError:
        print("✗ FFmpeg is not found in PATH")
        return False
    except Exception as e:
        print(f"✗ Error checking FFmpeg: {e}")
        return False


def check_pytgcalls():
    """Check if py-tgcalls is properly installed"""
    try:
        import pytgcalls
        print(f"✓ pytgcalls is installed")
        try:
            from pytgcalls import PyTgCalls
            print(f"✓ PyTgCalls can be imported")
            return True
        except ImportError as e:
            print(f"✗ Cannot import PyTgCalls: {e}")
            return False
    except ImportError:
        print("✗ pytgcalls is not installed")
        return False


async def main():
    print("\n" + "="*60)
    print("  FallenMusic Bot - Diagnostic Check")
    print("="*60 + "\n")
    
    # Check requirements
    has_nodejs = check_nodejs()
    has_ffmpeg = check_ffmpeg()
    has_pytgcalls = check_pytgcalls()
    
    print("\n" + "="*60)
    
    if not has_nodejs:
        print("\n⚠️  CRITICAL: Node.js is required for PyTgCalls")
        print("\nTo fix this:")
        print("1. Download from: https://nodejs.org/")
        print("2. Install Node.js (LTS version recommended)")
        print("3. Restart your terminal/PowerShell")
        print("4. Run: node --version (to verify)")
    
    if not has_ffmpeg:
        print("\n⚠️  WARNING: FFmpeg is recommended for audio processing")
        print("\nTo fix this:")
        print("1. Download from: https://ffmpeg.org/download.html")
        print("2. Or install via: choco install ffmpeg")
        print("3. Restart your terminal/PowerShell")
        print("4. Run: ffmpeg -version (to verify)")
    
    if has_nodejs and has_ffmpeg and has_pytgcalls:
        print("\n✓ All dependencies are properly installed!")
        print("\nYour bot should work. If it's still hanging:")
        print("- Check the terminal output for error messages")
        print("- The Node.js process might need time to start (30 seconds)")
    
    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
