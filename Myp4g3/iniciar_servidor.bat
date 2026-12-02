@echo off
title MotoVerse GTA - Servidor Django

REM ─────────────────────────────────────────────────────────
REM  Arranca el servidor de desarrollo de Django para MotoVerse
REM  Uso: Doble clic en este archivo, o ejecutarlo desde la terminal.
REM
REM  La pagina estara disponible en: http://127.0.0.1:8000
REM ─────────────────────────────────────────────────────────

echo.
echo  ███╗   ███╗ ██████╗ ████████╗ ██████╗  ██╗   ██╗███████╗██████╗ ███████╗███████╗
echo  ████╗ ████║██╔═══██╗╚══██╔══╝██╔═══██╗ ██║   ██║██╔════╝██╔══██╗██╔════╝██╔════╝
echo  ██╔████╔██║██║   ██║   ██║   ██║   ██║ ██║   ██║█████╗  ██████╔╝███████╗█████╗
echo  ██║╚██╔╝██║██║   ██║   ██║   ██║   ██║ ╚██╗ ██╔╝██╔══╝  ██╔══██╗╚════██║██╔══╝
echo  ██║ ╚═╝ ██║╚██████╔╝   ██║   ╚██████╔╝  ╚████╔╝ ███████╗██║  ██║███████║███████╗
echo  ╚═╝     ╚═╝ ╚═════╝    ╚═╝    ╚═════╝    ╚═══╝  ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝
echo.
echo  [GTA Online Motorcycles - Sitio de Promocion]
echo  Iniciando servidor Django...
echo.

REM Ruta al Python del entorno virtual (Tr4sh4n)
SET PYTHON="%~dp0..\Tr4sh4n\Scripts\python.exe"

REM Carpeta donde esta manage.py
SET MANAGE="%~dp0manage.py"

REM Verifica que Python exista
IF NOT EXIST %PYTHON% (
    echo [ERROR] No se encontro el entorno virtual en:
    echo         %PYTHON%
    echo.
    echo  Asegurate de que el entorno virtual "Tr4sh4n" esta en:
    echo  C:\Users\PC\Desktop\Proyecto1\Tr4sh4n\
    echo.
    pause
    exit /b 1
)

echo  Servidor corriendo en: http://127.0.0.1:8000
echo  Presiona CTRL+C para detenerlo.
echo.

%PYTHON% %MANAGE% runserver

pause
