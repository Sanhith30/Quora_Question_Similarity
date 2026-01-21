#!/bin/bash

# Deployment script for Quora Duplicate Detector
# This script automates the deployment process

echo "🚀 Quora Duplicate Detector - Deployment Script"
echo "================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

# Check if git is installed
if ! command -v git &> /dev/null; then
    print_error "Git is not installed. Please install git first."
    exit 1
fi

print_success "Git is installed"

# Check if Python is installed
if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
    print_error "Python is not installed. Please install Python 3.8+ first."
    exit 1
fi

print_success "Python is installed"

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    print_warning "Initializing git repository..."
    git init
    print_success "Git repository initialized"
else
    print_success "Git repository already initialized"
fi

# Add all files
echo ""
echo "📦 Adding files to git..."
git add .
print_success "Files added"

# Commit
echo ""
read -p "Enter commit message (default: 'Initial commit'): " commit_message
commit_message=${commit_message:-"Initial commit: Production-ready Quora Duplicate Detector"}

git commit -m "$commit_message"
print_success "Changes committed"

# Ask for GitHub repository URL
echo ""
echo "🔗 GitHub Setup"
read -p "Enter your GitHub repository URL (e.g., https://github.com/username/repo.git): " repo_url

if [ -n "$repo_url" ]; then
    # Check if remote already exists
    if git remote | grep -q "origin"; then
        git remote set-url origin "$repo_url"
        print_success "Remote origin updated"
    else
        git remote add origin "$repo_url"
        print_success "Remote origin added"
    fi
    
    # Push to GitHub
    echo ""
    echo "📤 Pushing to GitHub..."
    git push -u origin main || git push -u origin master
    print_success "Code pushed to GitHub"
else
    print_warning "Skipping GitHub push. You can push manually later."
fi

# Vercel deployment
echo ""
echo "☁️ Vercel Deployment"
read -p "Do you want to deploy to Vercel now? (y/n): " deploy_vercel

if [ "$deploy_vercel" = "y" ] || [ "$deploy_vercel" = "Y" ]; then
    # Check if Vercel CLI is installed
    if ! command -v vercel &> /dev/null; then
        print_warning "Vercel CLI not found. Installing..."
        npm install -g vercel
    fi
    
    print_success "Vercel CLI is ready"
    
    echo ""
    echo "🚀 Deploying to Vercel..."
    vercel --prod
    
    print_success "Deployment complete!"
else
    print_warning "Skipping Vercel deployment"
    echo ""
    echo "To deploy later, run:"
    echo "  npm install -g vercel"
    echo "  vercel --prod"
fi

# Docker build (optional)
echo ""
read -p "Do you want to build Docker image? (y/n): " build_docker

if [ "$build_docker" = "y" ] || [ "$build_docker" = "Y" ]; then
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed"
    else
        echo "🐳 Building Docker image..."
        docker build -t quora-detector .
        print_success "Docker image built successfully"
        
        echo ""
        echo "To run the Docker container:"
        echo "  docker run -p 5000:5000 quora-detector"
    fi
fi

# Summary
echo ""
echo "================================================"
echo "✨ Deployment Summary"
echo "================================================"
echo ""
print_success "Code committed to git"
if [ -n "$repo_url" ]; then
    print_success "Code pushed to GitHub: $repo_url"
fi
if [ "$deploy_vercel" = "y" ] || [ "$deploy_vercel" = "Y" ]; then
    print_success "Deployed to Vercel"
fi
echo ""
echo "📚 Next Steps:"
echo "  1. Update README.md with your live URL"
echo "  2. Test all endpoints"
echo "  3. Take screenshots for portfolio"
echo "  4. Write LinkedIn post"
echo "  5. Add to resume"
echo ""
echo "📖 Documentation:"
echo "  • README.md - Project overview"
echo "  • QUICK_START.md - Quick setup guide"
echo "  • DEPLOYMENT_GUIDE.md - Detailed deployment"
echo "  • API_DOCUMENTATION.md - API reference"
echo ""
echo "🎉 Congratulations! Your project is ready!"
echo ""
