@echo off
REM Create a new agent project directory with app_spec.txt, claude-progress.txt, init.sh.
REM Usage: bin\create_project.bat [project_name]
REM Run from repo root.

set SCRIPT_DIR=%~dp0
set ROOT_DIR=%SCRIPT_DIR%..
set PROJECT_NAME=%~1
if "%PROJECT_NAME%"=="" set PROJECT_NAME=my_agent_project
set TARGET=%ROOT_DIR%\%PROJECT_NAME%

mkdir "%TARGET%" 2>nul
echo Created project directory: %TARGET%

if exist "%ROOT_DIR%\prompts\app_spec.txt" (
  copy /Y "%ROOT_DIR%\prompts\app_spec.txt" "%TARGET%\app_spec.txt" >nul
  echo Copied app_spec.txt
)

echo # Session progress (updated by the coding agent) > "%TARGET%\claude-progress.txt"
echo Created claude-progress.txt

(
echo # Placeholder: replace with commands to install deps and start the app
echo echo Edit init.sh to install dependencies and start your application.
) > "%TARGET%\init.sh"
echo Created init.sh

echo Done. Run the agent with: bin\build.bat %PROJECT_NAME%
