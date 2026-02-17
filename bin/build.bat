@echo off
REM Run the long-running agent on a project directory. Uses ROOT_DIR\venv\Scripts\python.exe
REM Usage: bin\build.bat [project_dir]
REM Example: bin\build.bat my_agent_project

set SCRIPT_DIR=%~dp0
set ROOT_DIR=%SCRIPT_DIR%..
set PROJECT_DIR=%~1
if "%PROJECT_DIR%"=="" set PROJECT_DIR=agent_project
set PYTHON=%ROOT_DIR%\venv\Scripts\python.exe
set RUN_AGENT=%ROOT_DIR%\run_agent.py

if not exist "%PYTHON%" (
  echo Error: venv Python not found at %PYTHON%
  echo Create venv with: python -m venv venv
  exit /b 1
)
if not exist "%RUN_AGENT%" (
  echo Error: run_agent.py not found at %RUN_AGENT%
  exit /b 1
)

cd /d "%ROOT_DIR%"
shift
"%PYTHON%" "%RUN_AGENT%" --project-dir "%PROJECT_DIR%" %*
