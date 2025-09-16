# InferSight

A comprehensive deepfake detection and steganography analysis platform that helps identify manipulated media and hidden information in digital files.

## Features

- **Deepfake Detection**: Advanced AI-powered detection of deepfake videos and images
- **Steganography Analysis**: Detection of hidden information in digital files
- **User-Friendly Interface**: Modern web interface for easy file upload and analysis
- **Real-time Processing**: Fast analysis with progress tracking
- **Multiple File Formats**: Support for various image and video formats


## Project Structure

```
InferSight/
├── Deepfake/                 # Deepfake detection module
│   ├── backend/             # Python backend services
│   ├── frontend/            # React frontend application
│   └── tests/               # Test files
├── deepfake_integrated/     # Integrated deepfake detection
├── src/                     # Main source files
│   ├── Files/              # File handling utilities
│   └── pages/              # Web pages and static assets
└── README.md               # This file
```

## Getting Started

### Prerequisites

- Python 3.8+
- Node.js 14+
- npm or yarn

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/harsha-reddy03/InferSight.git
   cd InferSight
   ```

2. **Backend Setup**
   ```bash
   cd Deepfake/backend
   pip install -r requirements.txt
   ```

3. **Frontend Setup**
   ```bash
   cd Deepfake/frontend
   npm install
   # or
   yarn install
   ```

### Running the Application

1. **Start the Backend Server**
   ```bash
   cd Deepfake/backend
   python server.py
   ```

2. **Start the Frontend Development Server**
   ```bash
   cd Deepfake/frontend
   npm start
   # or
   yarn start
   ```

3. **Access the Application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000

## Usage

1. Navigate to the web interface
2. Upload an image or video file for analysis
3. Select the type of analysis (Deepfake Detection or Steganography)
4. Wait for the analysis to complete
5. View the detailed results and confidence scores

## Technologies Used

- **Backend**: Python, Flask, TensorFlow/PyTorch
- **Frontend**: React.js, Tailwind CSS
- **AI/ML**: Deep learning models for media analysis
- **File Processing**: OpenCV, PIL, FFmpeg

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

- GitHub: [@harsha-reddy03](https://github.com/harsha-reddy03)
- Project Link: [https://github.com/harsha-reddy03/InferSight](https://github.com/harsha-reddy03/InferSight)

## Acknowledgments

- Deep learning community for open-source models
- OpenCV and other open-source libraries
- React and Python communities for excellent documentation
