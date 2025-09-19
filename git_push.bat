@echo off
echo Billboard Framework Git Push Task
echo ================================
echo.

REM Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python and try again.
    pause
    exit /b 1
)

REM Check if Git is installed
where git >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo Error: Git is not installed or not in PATH.
    echo Please install Git and try again.
    pause
    exit /b 1
)

REM Get the directory of this batch file
set "SCRIPT_DIR=%~dp0"

REM Parse command line arguments
set REMOTE=
set MESSAGE=
set BRANCH=main
set DIRECTORY=%SCRIPT_DIR%

:parse_args
if "%~1"=="" goto run_script
if /i "%~1"=="--remote" (
    set "REMOTE=%~2"
    shift
    shift
    goto parse_args
)
if /i "%~1"=="--message" (
    set "MESSAGE=%~2"
    shift
    shift
    goto parse_args
)
if /i "%~1"=="--branch" (
    set "BRANCH=%~2"
    shift
    shift
    goto parse_args
)
if /i "%~1"=="--directory" (
    set "DIRECTORY=%~2"
    shift
    shift
    goto parse_args
)
if /i "%~1"=="--help" (
    echo Usage: git_push.bat [options]
    echo.
    echo Options:
    echo   --remote URL      Remote repository URL
    echo   --message MSG     Commit message
    echo   --branch BRANCH   Branch to push to (default: main)
    echo   --directory DIR   Directory to run git commands in (default: script location)
    echo   --help            Show this help message
    echo.
    pause
    exit /b 0
)
echo Unknown option: %~1
shift
goto parse_args

:run_script
echo Running Git Push Task...
echo.

REM Build the command
set "CMD=python "%SCRIPT_DIR%git_push_task.py""
if defined REMOTE set "CMD=%CMD% --remote "%REMOTE%""
if defined MESSAGE set "CMD=%CMD% --message "%MESSAGE%""
if "%BRANCH%" neq "main" set "CMD=%CMD% --branch "%BRANCH%""
if "%DIRECTORY%" neq "%SCRIPT_DIR%" set "CMD=%CMD% --directory "%DIRECTORY%""

REM Run the command
echo Executing: %CMD%
echo.
%CMD%

echo.
if %ERRORLEVEL% neq 0 (
    echo Error: Git Push Task failed.
    pause
    exit /b 1
) else (
    echo Git Push Task completed successfully.
    pause
    exit /b 0
)