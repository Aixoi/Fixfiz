# Deployment Guide

## Project Structure

This is a full-stack application with:
- **Backend**: Python FastAPI application in `/backend`
- **Frontend**: React application with Create React App in `/frontend`

## Prerequisites

- Node.js 22+ (for frontend)
- Python 3.9+ (for backend)
- npm or yarn
- All environment variables configured

## Environment Variables

The following environment variables are required and are already configured in the sandbox:

- `NEXT_PUBLIC_APP_URL` - Public application URL
- `DATABASE_URL` - MongoDB connection string
- `DIRECT_URL` - Direct database URL
- `STRIPE_SECRET_KEY` - Stripe secret key for payments
- `STRIPE_WEBHOOK_SECRET` - Stripe webhook secret
- `NEXTAUTH_SECRET` - NextAuth secret for authentication
- `NEXTAUTH_URL` - NextAuth URL
- `OPENAI_API_KEY` - OpenAI API key for AI features
- `BLACKBOX_API_KEY` - Blackbox AI API key
- `SENDGRID_API_KEY` - SendGrid API key for emails
- `CRM_WEBHOOK_URL` - CRM webhook URL
- `CRM_API_KEY` - CRM API key

## Installation Status

✅ **All dependencies installed successfully**
✅ **Backend imports verified**
✅ **Frontend built successfully**
✅ **Deployment files created**

### Backend Dependencies
- FastAPI 0.110.1
- Uvicorn 0.25.0
- MongoDB (Motor 3.3.1)
- Stripe SDK
- OpenAI/Blackbox AI integration
- SendGrid for emails
- All required packages installed

### Frontend Dependencies
- React 19.0.0
- Radix UI components
- Axios for API calls
- Tailwind CSS
- All required packages installed

## Fixed Issues

1. **emergentintegrations package**: Created stub implementation with:
   - LLM chat functionality (OpenAI/Blackbox integration)
   - Stripe payment integration
   - Vision and voice AI stubs

2. **Plugin directory**: Fixed hardcoded path to use environment variable or relative path

3. **date-fns compatibility**: Downgraded from 4.1.0 to 3.0.0 for compatibility with react-day-picker

4. **ajv dependency**: Added ajv@^8.0.0 to fix build issues

## Deployment to Vercel

### Option 1: Vercel CLI

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel --prod
```

### Option 2: GitHub Integration

1. Push code to GitHub repository
2. Connect repository to Vercel
3. Configure environment variables in Vercel dashboard
4. Deploy automatically on push

### Option 3: Manual Deployment

The project is already configured with:
- `vercel.json` - Vercel configuration
- `requirements.txt` - Python dependencies
- `runtime.txt` - Python version
- `.vercelignore` - Files to exclude from deployment

## Running Locally

### Backend
```bash
cd backend
python3 -m uvicorn server:app --reload --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm start
```

## Build Process

### Frontend Build
```bash
cd frontend
npm install --legacy-peer-deps
npm run build
```

Build output: `/frontend/build`

### Backend
No build step required - Python runs directly

## API Endpoints

Backend API is served at `/api/*` routes:
- `/api/health` - Health check
- `/api/leads` - Lead management
- `/api/services` - Service information
- `/api/payments` - Payment processing
- `/api/chat` - AI chat functionality
- `/api/agents` - Multi-agent system

## Static Files

Frontend static files are served from `/frontend/build`

## Test Accounts

**Admin Account (TEST ONLY)**
- Email: admin.test@example.com
- Password: TestAdmin123!

**User Account (TEST ONLY)**
- Email: user.test@example.com
- Password: TestUser123!

**Test Lead (TEST ONLY)**
- Name: John Test
- Email: john.test+lead@example.com
- Phone: +10000000000

**Stripe Test Cards**
- Card: 4242 4242 4242 4242
- Expiry: Any future date
- CVC: Any 3 digits

## Architecture Notes

### Backend (Python FastAPI)
- Multi-agent system with orchestration
- Plugin architecture for extensibility
- Integrated payment processing (Stripe)
- AI services (OpenAI/Blackbox)
- Email notifications (SendGrid)
- Database: MongoDB

### Frontend (React)
- Component-based architecture
- Radix UI for accessible components
- Tailwind CSS for styling
- React Router for navigation
- Form validation with Zod

## Monitoring and Logs

- Backend logs available in Vercel function logs
- Frontend served as static files
- Set up error tracking with Sentry (optional)
- Monitor API performance in Vercel dashboard

## Security Considerations

1. All API keys are environment variables
2. CORS configured for production
3. Input validation on all endpoints
4. Authentication via NextAuth
5. Rate limiting enabled
6. Webhook signature verification for Stripe

## Troubleshooting

### Build Failures
- Check Node.js version (22+)
- Clear npm cache: `npm cache clean --force`
- Reinstall dependencies: `rm -rf node_modules && npm install --legacy-peer-deps`

### Backend Import Errors
- Verify all Python dependencies installed
- Check Python version (3.9+)
- Verify emergentintegrations stubs are present

### Database Connection Issues
- Verify DATABASE_URL is set correctly
- Check MongoDB connection string format
- Ensure IP whitelist includes Vercel IPs

## Support

For issues or questions:
1. Check logs in Vercel dashboard
2. Review error messages
3. Verify environment variables
4. Check API endpoint responses

## Next Steps

1. Deploy to Vercel using one of the methods above
2. Configure custom domain (optional)
3. Set up monitoring and alerts
4. Enable analytics
5. Configure CDN and edge caching
6. Set up CI/CD pipeline
