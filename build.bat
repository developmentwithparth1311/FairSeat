@echo off
echo ========================================================
echo   FairSeat Allocation Engine - Windows Build Script
echo ========================================================
echo.

where g++ >nul 2>&1
if %errorlevel% neq 0 (
    where clang++ >nul 2>&1
    if %errorlevel% neq 0 (
        echo [ERROR] No C++ compiler (g++ or clang++) found on PATH.
        echo.
        echo Please install MinGW-w64:
        echo   - Via MSYS2: https://www.msys2.org
        echo   - Via Winget: winget install MSYS2.MSYS2
        echo   - Via Chocolatey: choco install mingw
        echo Or run inside WSL (Windows Subsystem for Linux).
        echo.
        pause
        exit /b 1
    )
    set CXX=clang++
) else (
    set CXX=g++
)

echo Using compiler: %CXX%
echo Compiling allocator_runner.exe...

%CXX% -std=c++17 -Wall -Wextra -O2 -Iinclude -o allocator_runner.exe src\runner.cpp src\allocator.cpp src\csv_utils.cpp src\scoring.cpp src\explain_export.cpp src\allocation_policy.cpp

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Compilation failed.
    pause
    exit /b %errorlevel%
)

echo.
echo [SUCCESS] allocator_runner.exe built successfully!
echo You can now run the web interface.
echo.
