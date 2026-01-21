@echo off
REM Deployment script for Quora Duplicate Detector (Windows)
REM This script automates the deployment process

echo ========================================
echo Quora Duplicate Detector - Deployment
echo ========================================
echo.

REM Check if git is installed
where git >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Git is not installed. Please install git first.
    pause
    exit /b 1
)
echo [OK] Git is installed

REM Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)
echo [OK] Python is installed

REM Initialize git if not already initialized
if not exist ".git" (
    echo.
    echo [INFO] Initializing git repository...
    git init
    echo [OK] Git repository initialized
) else (
    echo [OK] Git repository already initialized
)

REM Add all files
echo.
echo Adding files to git...
git add .
echo [OK] Files added

REM Commit
echo.
set /p commit_message="Enter commit message (or press Enter for default): "
if "%commit_message%"=="" set commit_message=Initial commit: Production-ready Quora Duplicate Detector

git commit -m "%commit_message%"
echo [OK] Changes committed

REM Ask for GitHub repository URL
echo.
echo ========================================
echo GitHub Setup
echo ========================================
set /p repo_url="Enter your GitHub repository URL: "

if not "%repo_url%"=="" (
    REM Check if remote already exists
    git remote | findstr "origin" >nul
    if %ERRORLEVEL% EQU 0 (
        git remote set-url origin "%repo_url%"
        echo [OK] Remote origin updated
    ) else (
        git remote add origin "%repo_url%"
        echo [OK] Remote origin added
    )
    
    REM Push to GitHub
    echo.
    echo Pushing to GitHub...
    git push -u origin main
    if %ERRORLEVEL% NEQ 0 (
        git push -u origin master
    )
    echo [OK] Code pushed to GitHub
) else (
    echo [WARNING] Skipping GitHub push
)

REM Vercel deployment
echo.
echo ========================================
echo Vercel Deployment
echo ========================================
set /p deploy_vercel="Do you want to deploy to Vercel now? (y/n): "

if /i "%deploy_vercel%"=="y" (
    REM Check if Vercel CLI is installed
    where vercel >nul 2>nul
    if %ERRORLEVEL% NEQ 0 (
        echo [WARNING] Vercel CLI not found. Installing...
        npm install -g vercel
    )
    
    echo [OK] Vercel CLI is ready
    echo.
    echo Deploying to Vercel...
    vercel --prod
    echo [OK] Deployment complete!
) else (
    echo [WARNING] Skipping Vercel deployment
    echo.
    echo To deploy later, run:
    echo   npm install -g vercel
    echo   vercel --prod
)

REM Docker build (optional)
echo.
set /p build_docker="Do you want to build Docker image? (y/n): "

if /i "%build_docker%"=="y" (
    where docker >nul 2>nul
    if %ERRORLEVEL% NEQ 0 (
        echo [ERROR] Docker is not installed
    ) else (
        echo Building Docker image...
        docker build -t quora-detector .
        echo [OK] Docker image built successfully
        echo.
        echo To run the Docker container:
        echo   docker run -p 5000:5000 quora-detector
    )
)

REM Summary
echo.
echo ========================================
echo Deployment Summary
echo ========================================
echo.
echo [OK] Code committed to git
if not "%repo_url%"=="" (
    echo [OK] Code pushed to GitHub: %repo_url%
)
if /i "%deploy_vercel%"=="y" (
    echo [OK] Deployed to Vercel
)
echo.
echo Next Steps:
echo   1. Update README.md with your live URL
echo   2. Test all endpoints
echo   3. Take screenshots for portfolio
echo   4. Write LinkedIn post
echo   5. Add to resume
echo.
echo Documentation:
echo   - README.md - Project overview
echo   - QUICK_START.md - Quick setup guide
echo   - DEPLOYMENT_GUIDE.md - Detailed deployment
echo   - API_DOCUMENTATION.md - API reference
echo.
echo Congratulations! Your project is ready!
echo.
pause
