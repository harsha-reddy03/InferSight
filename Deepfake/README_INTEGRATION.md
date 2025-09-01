# Deepfake Detection System Integration

This document explains how to use the integrated deepfake detection system that connects the frontend webpage with the backend API.

## Prerequisites

1. Python 3.8 or higher
2. pip (Python package manager)
3. A web browser

## Setup Instructions

### 1. Start the Backend Server

**Option A: Using the batch script (Windows)**
```bash
# Navigate to the Deepfake folder
cd Deepfake

# Run the startup script
start_backend.bat
```

**Option B: Manual setup**
```bash
# Navigate to the backend folder
cd Deepfake/backend

# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn server:app --host 0.0.0.0 --port 8000 --reload
```

The backend server will start on `http://localhost:8000`

### 2. Access the Frontend

Open your web browser and navigate to:
```
file:///path/to/your/InferSight/src/pages/deepfake.html
```

Or serve the pages using a local web server:
```bash
# Navigate to the src/pages folder
cd src/pages

# Start a simple HTTP server (Python 3)
python -m http.server 8080

# Then access: http://localhost:8080/deepfake.html
```

## How to Use

1. **Open the Deepfake Detection Page**: Navigate to the deepfake.html page in your browser

2. **Select File Type**: Click either "Image" or "Video" button to set the file type filter

3. **Upload File**: Click "Choose File" and select an image or video file for analysis

4. **Start Analysis**: Click "Upload" to begin the deepfake detection process

5. **Monitor Progress**: The system will show real-time progress of the analysis

6. **View Results**: Once complete, the results will display showing:
   - Whether the content is REAL or FAKE
   - Confidence score
   - Deepfake probability percentage
   - Processing time
   - Models used for analysis

## API Endpoints

The backend provides the following endpoints:

- `POST /api/upload` - Upload a file for analysis
- `GET /api/analysis/{upload_id}` - Check analysis progress
- `GET /api/result/{upload_id}` - Get final detection results
- `GET /api/history` - Get recent detection history
- `GET /api/health` - Health check endpoint

## Troubleshooting

### Backend Issues
- **Port already in use**: Change the port in the startup command or kill existing processes
- **Missing dependencies**: Run `pip install -r requirements.txt` again
- **MongoDB connection**: Ensure MongoDB is running and accessible

### Frontend Issues
- **CORS errors**: The backend is configured to allow all origins for development
- **File upload fails**: Check file size limits and supported formats
- **Progress not updating**: Check browser console for JavaScript errors

### Common Error Messages
- **"Upload failed"**: Check if backend server is running
- **"Analysis not found"**: The upload ID may have expired
- **"Analysis failed"**: There was an error processing the file

## File Format Support

- **Images**: JPEG, PNG, BMP, TIFF
- **Videos**: MP4, AVI, MOV, MKV
- **Maximum file size**: Configured in the backend (default: 100MB)

## Security Notes

- This is a development setup with CORS enabled for all origins
- For production, configure proper CORS settings
- Implement authentication and rate limiting as needed
- Secure the MongoDB connection with proper credentials

## Development

To modify the integration:
- Frontend: Edit `src/pages/deepfake.html`
- Backend: Edit files in `Deepfake/backend/`
- API changes: Update both frontend JavaScript and backend endpoints
