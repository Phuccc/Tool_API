@echo off

setlocal

REM Thay đổi đường dẫn virtualenv nếu khác
set "VENV_PATH=%~dp0venv"
set "PROJECT_PATH=%~dp0"

IF NOT EXIST "%VENV_PATH%\Scripts\activate.bat" (
    echo [ERROR] Virtualenv khong ton tai tai %%VENV_PATH%%\Scripts\activate.bat
    goto :eof
)

call "%VENV_PATH%\Scripts\activate.bat"
cd /d "%PROJECT_PATH%"

python manage.py runserver 0.0.0.0:20001 --noreload --nothreading

endlocal
