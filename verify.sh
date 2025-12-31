#!/bin/bash
# Verification script for deployment readiness

echo "=================================="
echo "🔍 NOWHERE Digital Platform Verification"
echo "=================================="
echo ""

# Check Python
echo "📦 Checking Python..."
python3 --version || { echo "❌ Python 3 not found"; exit 1; }
echo "✅ Python installed"
echo ""

# Check Node
echo "📦 Checking Node.js..."
node --version || { echo "❌ Node.js not found"; exit 1; }
echo "✅ Node.js installed"
echo ""

# Check backend imports
echo "🐍 Verifying backend imports..."
cd backend
python3 -c "import server; print('✅ Backend imports successful')" || { echo "❌ Backend import failed"; exit 1; }
cd ..
echo ""

# Check frontend build
echo "⚛️  Verifying frontend build..."
if [ -d "frontend/build" ]; then
    echo "✅ Frontend build exists"
    echo "   - $(du -sh frontend/build | cut -f1) total size"
else
    echo "❌ Frontend build not found"
    exit 1
fi
echo ""

# Check deployment files
echo "📄 Checking deployment files..."
FILES=(
    "vercel.json"
    "requirements.txt"
    "runtime.txt"
    ".vercelignore"
    "DEPLOYMENT.md"
    "DEPLOYMENT_SUMMARY.md"
)

for file in "${FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ $file missing"
        exit 1
    fi
done
echo ""

# Check environment variables
echo "🔐 Checking environment variables..."
ENV_VARS=(
    "DATABASE_URL"
    "STRIPE_SECRET_KEY"
    "OPENAI_API_KEY"
    "SENDGRID_API_KEY"
)

for var in "${ENV_VARS[@]}"; do
    if [ -n "${!var}" ]; then
        echo "✅ $var is set"
    else
        echo "⚠️  $var not set (will need to be configured in Vercel)"
    fi
done
echo ""

echo "=================================="
echo "✅ VERIFICATION COMPLETE"
echo "=================================="
echo ""
echo "🚀 Ready to deploy!"
echo ""
echo "Deploy with: vercel --prod"
echo ""
