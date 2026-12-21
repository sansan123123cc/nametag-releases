@echo off
setlocal
cd /d "%~dp0"
title 이름표 한 번에 학습
echo [이름표] 모아둔 자료 정리 → 학습 → 새 모델 넣기 (창 닫으면 멈춤)
echo.
set NT_NOPAUSE=1
if not exist venv\Scripts\python.exe (
  echo 처음이라 학습 환경부터 설치한다. 10분쯤 걸린다...
  call 1_환경설치.bat
)
if not exist venv\Scripts\python.exe ( echo 환경 설치가 안 됐다. 위 메시지를 보고 메뉴 [학습 - 1. 환경 설치] 를 다시 해라. & pause & exit /b 1 )
venv\Scripts\python.exe train.py --install
echo.
echo 끝. 이름표를 껐다 켜면 새 모델을 쓴다.
pause
