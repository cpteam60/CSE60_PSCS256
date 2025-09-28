# 🚀 How to Run AI Vision Chat Assistant Correctly

## ✅ **CORRECT STARTUP SEQUENCE**

### **Step 1: Start Backend Server**
```bash
# Navigate to API directory
cd api

# Start the backend server
uvicorn app:app --host 127.0.0.1 --port 8010
```

### **Step 2: Start Frontend Server (New Terminal)**
```bash
# Navigate to Web directory
cd web

# Start the frontend server
npm run dev
```

## 🔧 **TROUBLESHOOTING**

### **If Backend Fails:**
- Make sure you're in the `api` directory
- Check if all dependencies are installed: `pip install -r requirements.txt`
- Verify Python environment is activated

### **If Frontend Fails:**
- Make sure you're in the `web` directory
- Check if dependencies are installed: `npm install`
- Verify Node.js is installed

## 📋 **QUICK START COMMANDS**

### **Windows PowerShell:**
```powershell
# Terminal 1 - Backend
cd api
uvicorn app:app --host 127.0.0.1 --port 8010

# Terminal 2 - Frontend
cd web
npm run dev
```

### **Linux/Mac:**
```bash
# Terminal 1 - Backend
cd api
uvicorn app:app --host 127.0.0.1 --port 8010

# Terminal 2 - Frontend
cd web
npm run dev
```

## ✅ **VERIFICATION**

### **Check Backend:**
- Open: http://127.0.0.1:8010/health
- Should return: `{"status":"ok"}`

### **Check Frontend:**
- Open: http://localhost:3000
- Should show the chat interface

## 🎯 **EXPECTED RESULT**

- **Backend**: Running on port 8010 ✅
- **Frontend**: Running on port 3000 ✅
- **No 422 errors**: Chat completion working ✅
- **Image analysis**: Realistic object detection ✅
