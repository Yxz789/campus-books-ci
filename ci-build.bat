@echo off
REM Jenkins 构建脚本：跑单元测试并产出 JUnit 报告
set PY=C:\Users\27291\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe
echo [1/2] Python: %PY%
%PY% --version
echo [2/2] Running pytest ...
%PY% -m pytest tests -q --junitxml=report.xml
set RC=%ERRORLEVEL%
echo pytest exit code = %RC%
exit /b %RC%