# AI Vision Chat Assistant

A production-ready AI-powered visual learning assistant that combines computer vision with natural language processing to provide intelligent image analysis and contextual conversations.

## 🎯 Project Overview

This project implements a comprehensive AI Vision Chat Assistant designed for educational purposes, particularly aligned with SDG-4 (Quality Education Initiative). The system enables users to upload images and engage in intelligent conversations about the visual content, making it an ideal tool for visual learning, accessibility, and educational support.

### Key Features

- **Real-time Image Analysis**: YOLOv8 object detection and CLIP scene understanding
- **Intelligent Chat**: OpenAI GPT-3.5 and Anthropic Claude integration with contextual responses
- **Modern Web Interface**: Next.js 14 with TypeScript, Tailwind CSS, and PWA capabilities
- **Conversation Management**: Persistent chat history with PostgreSQL database
- **Progressive Web App**: Installable, offline-capable, and mobile-responsive
- **Multi-language Support**: Internationalization scaffolding for global accessibility
- **Dark/Light Theme**: User-friendly interface with theme switching

## 🏗️ Architecture

### Backend (FastAPI + PostgreSQL)
```
api/
├── app.py                 # FastAPI application entry point
├── core/
│   ├── config.py         # Application settings and environment variables
│   └── db.py             # Database configuration and session management
├── models/               # SQLAlchemy database models
│   ├── user.py          # User model
│   ├── conversation.py  # Conversation model
│   ├── message.py       # Message model
│   ├── image.py         # Image model
│   └── feedback.py      # Feedback model
├── routers/             # API route handlers
│   ├── auth.py          # Authentication endpoints
│   ├── chat.py          # Chat and conversation management
│   └── vision.py        # Image analysis endpoints
├── services/            # Business logic services
│   ├── nlp_service.py   # Natural language processing (OpenAI/Anthropic)
│   └── vision_service.py # Computer vision (YOLOv8/CLIP)
└── alembic/             # Database migrations
```

### Frontend (Next.js 14 + TypeScript)
```
web/
├── src/
│   ├── app/             # Next.js App Router
│   │   ├── layout.tsx   # Root layout with providers
│   │   ├── page.tsx     # Home page
│   │   └── chat/        # Chat interface pages
│   ├── components/      # React components
│   │   ├── chat/        # Chat-specific components
│   │   ├── ThemeToggle.tsx
│   │   └── LocaleSwitcher.tsx
│   ├── lib/             # Utility libraries
│   │   ├── api.ts       # Axios configuration
│   │   └── chatService.ts # API service functions
│   ├── store/           # State management (Zustand)
│   └── i18n/            # Internationalization
├── public/              # Static assets
│   ├── manifest.json    # PWA manifest
│   └── icons/           # PWA icons
└── next.config.mjs      # Next.js configuration
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+** with pip
- **Node.js 18+** with npm
- **PostgreSQL 13+** (or SQLite for development)
- **Git** for version control

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd image-recognition-chatbot
   ```

2. **Backend Setup**
   ```bash
   cd api
   python -m venv .venv
   
   # Windows
   .venv\Scripts\activate
   
   # Linux/Mac
   source .venv/bin/activate
   
   pip install -r requirements.txt
   ```

3. **Database Setup**
   ```bash
   # Set up PostgreSQL database
   createdb ai_vision
   
   # Set environment variables
   export DATABASE_URL="postgresql+psycopg2://username:password@localhost:5432/ai_vision"
   
   # Run migrations
   alembic upgrade head
   ```

4. **Frontend Setup**
   ```bash
   cd ../web
npm install
   ```

5. **Environment Configuration**
   
   Create `api/.env`:
   ```env
   DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/ai_vision
   OPENAI_API_KEY=your_openai_api_key
   ANTHROPIC_API_KEY=your_anthropic_api_key
   LLM_PROVIDER=openai
   ENABLE_YOLO=1
   ENABLE_CLIP=0
   ```

   Create `web/.env.local`:
   ```env
   NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8010
   ```

### Running the Application

1. **Start the Backend**
   ```bash
   cd api
   .venv\Scripts\activate  # Windows
   # source .venv/bin/activate  # Linux/Mac
   
   uvicorn app:app --host 127.0.0.1 --port 8010 --reload
   ```

2. **Start the Frontend**
   ```bash
   cd web
   npm run dev
   ```

3. **Access the Application**
   - Frontend: http://localhost:3000
   - Backend API: http://127.0.0.1:8010
   - API Documentation: http://127.0.0.1:8010/docs

## 🔧 Configuration

### AI Services Configuration

#### OpenAI Integration
```env
OPENAI_API_KEY=sk-your-openai-api-key
LLM_PROVIDER=openai
```

#### Anthropic Claude Integration
```env
ANTHROPIC_API_KEY=sk-ant-your-anthropic-api-key
LLM_PROVIDER=anthropic
```

#### Computer Vision Models
```env
ENABLE_YOLO=1          # Enable YOLOv8 object detection
ENABLE_CLIP=1          # Enable CLIP scene understanding
```

### Database Configuration

#### PostgreSQL (Production)
```env
DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/ai_vision
```

#### SQLite (Development)
```env
DATABASE_URL=sqlite:///./sql_app.db
```

## 📱 Features Deep Dive

### 1. Image Analysis Pipeline

The system processes uploaded images through a sophisticated pipeline:

1. **Image Validation**: File type and size validation
2. **YOLOv8 Object Detection**: Real-time object detection with bounding boxes
3. **CLIP Scene Understanding**: Contextual scene description and labeling
4. **Analysis Aggregation**: Combines detection results into comprehensive analysis

### 2. Intelligent Chat System

The chat system provides contextual responses based on:

- **Image Analysis Context**: Incorporates detected objects and scene descriptions
- **Conversation History**: Maintains context across multiple messages
- **User Intent Recognition**: Understands questions about specific objects or scenes
- **Educational Focus**: Tailored responses for learning and accessibility

### 3. Progressive Web App (PWA)

The application is fully PWA-compliant with:

- **Installable**: Can be installed on mobile devices and desktops
- **Offline Support**: Basic offline functionality with service workers
- **Responsive Design**: Optimized for all screen sizes
- **App-like Experience**: Native app feel with modern web technologies

### 4. Conversation Management

- **Persistent Storage**: All conversations saved to PostgreSQL
- **Message History**: Complete chat history with timestamps
- **Conversation Switching**: Easy navigation between different conversations
- **Search and Filter**: Find specific conversations or messages

## 🛠️ Development

### Project Structure

The project follows a clean architecture pattern with clear separation of concerns:

- **API Layer**: FastAPI routers handle HTTP requests
- **Service Layer**: Business logic for AI and data processing
- **Data Layer**: SQLAlchemy models and database operations
- **Presentation Layer**: Next.js components and pages

### Database Schema

```sql
-- Users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Conversations table
CREATE TABLE conversations (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200),
    user_id INTEGER REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Messages table
CREATE TABLE messages (
    id SERIAL PRIMARY KEY,
    conversation_id INTEGER REFERENCES conversations(id),
    role VARCHAR(20) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Images table
CREATE TABLE images (
    id SERIAL PRIMARY KEY,
    filename VARCHAR(255) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    file_size INTEGER,
    mime_type VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Analysis results table
CREATE TABLE analysis_results (
    id SERIAL PRIMARY KEY,
    image_id INTEGER REFERENCES images(id),
    objects JSONB,
    labels JSONB,
    caption TEXT,
    model_used VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### API Endpoints

#### Chat Endpoints
- `POST /chat/complete` - Generate AI response
- `POST /chat/conversations` - Create new conversation
- `GET /chat/conversations` - List conversations
- `POST /chat/conversations/{id}/messages` - Add message
- `GET /chat/conversations/{id}/messages` - Get messages

#### Vision Endpoints
- `POST /vision/analyze` - Analyze uploaded image

#### Health Check
- `GET /health` - API health status

### Frontend Components

#### Core Components
- `Composer`: Chat input with image upload and drag-and-drop
- `MessageList`: Display chat messages with avatars and timestamps
- `ConversationList`: Sidebar for conversation management
- `MessageSection`: Main chat area combining message list and composer

#### State Management
- **Zustand Store**: Manages chat state, conversations, and messages
- **React Query**: Handles API data fetching and caching
- **Context Providers**: Theme and internationalization context

## 🚀 Deployment

### Production Deployment

#### Backend Deployment
1. **Environment Setup**
   ```bash
   export DATABASE_URL="postgresql+psycopg2://user:pass@host:5432/ai_vision"
   export OPENAI_API_KEY="your-key"
   export ANTHROPIC_API_KEY="your-key"
   ```

2. **Database Migration**
   ```bash
   alembic upgrade head
   ```

3. **Start Server**
   ```bash
   uvicorn app:app --host 0.0.0.0 --port 8010
   ```

#### Frontend Deployment
1. **Build Application**
   ```bash
   npm run build
   ```

2. **Deploy to Vercel/Netlify**
   ```bash
   # Vercel
   vercel --prod
   
   # Netlify
   netlify deploy --prod
   ```

### Docker Deployment (Optional)

```dockerfile
# Backend Dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8010"]

# Frontend Dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
CMD ["npm", "start"]
```

## 🧪 Testing

### Backend Testing
```bash
cd api
python -m pytest tests/
```

### Frontend Testing
```bash
cd web
npm test
```

### Integration Testing
```bash
# Test image upload and analysis
curl -X POST "http://127.0.0.1:8010/vision/analyze" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@test-image.jpg"

# Test chat completion
curl -X POST "http://127.0.0.1:8010/chat/complete" \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "Hello"}]}'
```

## 📊 Performance Considerations

### Backend Optimization
- **Database Indexing**: Optimized queries with proper indexes
- **Connection Pooling**: Efficient database connection management
- **Caching**: Redis integration for frequently accessed data
- **Async Processing**: Non-blocking I/O for better performance

### Frontend Optimization
- **Code Splitting**: Lazy loading of components
- **Image Optimization**: Next.js automatic image optimization
- **Bundle Analysis**: Webpack bundle analyzer for size optimization
- **Service Workers**: Caching strategies for offline functionality

## 🔒 Security

### Backend Security
- **Input Validation**: Pydantic models for request validation
- **CORS Configuration**: Proper cross-origin resource sharing
- **SQL Injection Prevention**: SQLAlchemy ORM protection
- **File Upload Security**: File type and size validation

### Frontend Security
- **XSS Protection**: React's built-in XSS protection
- **CSRF Protection**: SameSite cookies and CSRF tokens
- **Content Security Policy**: Strict CSP headers
- **Environment Variables**: Secure handling of API keys

## 🌍 Internationalization

The application supports multiple languages through a modular i18n system:

```typescript
// i18n/config.ts
export const supportedLocales = ['en', 'es', 'fr', 'de'];
export const defaultLocale = 'en';

// Usage in components
import { t } from '@/i18n/config';
const message = t('welcomeMessage');
```

## 📈 Monitoring and Analytics

### Backend Monitoring
- **Health Checks**: `/health` endpoint for service monitoring
- **Logging**: Structured logging with different levels
- **Error Tracking**: Comprehensive error handling and reporting
- **Performance Metrics**: Response time and throughput monitoring

### Frontend Analytics
- **User Interactions**: Track user engagement and feature usage
- **Performance Metrics**: Core Web Vitals monitoring
- **Error Tracking**: Client-side error reporting
- **Conversion Tracking**: Monitor user journey and conversions

## 🤝 Contributing

### Development Workflow
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Standards
- **Python**: Follow PEP 8 style guide
- **TypeScript**: Use strict type checking
- **React**: Follow React best practices and hooks
- **Testing**: Maintain test coverage above 80%

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI** for GPT-3.5 API
- **Anthropic** for Claude API
- **Ultralytics** for YOLOv8
- **Hugging Face** for CLIP model
- **Next.js Team** for the amazing framework
- **FastAPI Team** for the high-performance API framework

## 📞 Support

For support, email support@example.com or join our Slack channel.

## 🔮 Roadmap

### Phase 3: Advanced Features
- [ ] Real-time video analysis
- [ ] Advanced image editing tools
- [ ] Voice input/output
- [ ] Multi-user collaboration
- [ ] Advanced analytics dashboard

### Phase 4: Enterprise Features
- [ ] SSO integration
- [ ] Advanced user management
- [ ] Custom model training
- [ ] API rate limiting
- [ ] Advanced security features

---

**Built with ❤️ for Quality Education (SDG-4)**