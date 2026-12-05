
"""Cross-platform build script for FairSeat allocation engine.

Compiles allocator_runner across Windows, macOS, and Linux without needing 'make'.
Usage:
    python build_engine.py
"""

from pathlib import Path
import shutil
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parent

def build():
    print("=" * 60)
    print("  FairSeat Allocation Engine - Cross-Platform Build")
    print("=" * 60)
    print(f"Platform: {sys.platform}")

    is_windows = sys.platform == "win32"
    target_name = "allocator_runner.exe" if is_windows else "allocator_runner"
    target_path = REPO_ROOT / target_name

    sources = [
        "src/runner.cpp",
        "src/allocator.cpp",
        "src/csv_utils.cpp",
        "src/scoring.cpp",
        "src/explain_export.cpp",
        "src/allocation_policy.cpp",
    ]

    for src in sources:
        if not (REPO_ROOT / src).is_file():
            print(f"[ERROR] Source file missing: {src}")
            sys.exit(1)

    cxx = shutil.which("g++") or shutil.which("clang++")
    if cxx:
        print(f"Using C++ compiler: {cxx}")
        cmd = [
            cxx, "-std=c++17", "-Wall", "-Wextra", "-O2",
            f"-I{REPO_ROOT / 'include'}",
            "-o", str(target_path),
        ] + [str(REPO_ROOT / src) for src in sources]
        print(f"Compiling {target_name}...")
        res = subprocess.run(cmd, cwd=REPO_ROOT)
        if res.returncode == 0 and target_path.is_file():
            print(f"\n[SUCCESS] Successfully compiled {target_name}!")
            return
        print("[WARNING] Direct compilation failed; attempting make fallback...")

    make_bin = shutil.which("make") or shutil.which("mingw32-make")
    if make_bin:
        print(f"Using make: {make_bin}")
        res = subprocess.run([make_bin, "allocator_runner"], cwd=REPO_ROOT)
        if res.returncode == 0 and (target_path.is_file() or (REPO_ROOT / "allocator_runner").is_file()):
            print(f"\n[SUCCESS] Successfully compiled using {make_bin}!")
            return

    print("\n[ERROR] No suitable C++ compiler (g++, clang++, make) was found on your PATH.")
    if is_windows:
        print("\nOn Windows, you can install g++ via:")
        print("  1. MSYS2: https://www.msys2.org (run: pacman -S mingw-w64-ucrt-x86_64-gcc)")
        print("  2. Winget: winget install MSYS2.MSYS2")
        print("  3. Chocolatey: choco install mingw")
        print("  4. Or use WSL: wsl --install (run natively inside Ubuntu on Windows)")
    else:
        print("Please install build-essential / g++ using your package manager (e.g. sudo apt install build-essential).")
    sys.exit(1)

if __name__ == "__main__":
    build()
