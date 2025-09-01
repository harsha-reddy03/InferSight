#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for Deepfake Detection System
Tests all API endpoints with various scenarios as specified in the review request.
"""

import requests
import json
import time
import io
import os
from PIL import Image
import tempfile
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DeepfakeAPITester:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.api_url = f"{self.base_url}/api"
        self.session = requests.Session()
        self.test_results = []
        
    def log_test(self, test_name, success, details=""):
        """Log test result"""
        status = "✅ PASS" if success else "❌ FAIL"
        logger.info(f"{status} - {test_name}: {details}")
        self.test_results.append({
            'test': test_name,
            'success': success,
            'details': details
        })
    
    def create_test_image(self, size_kb=50):
        """Create a test image file in memory"""
        # Create a simple test image
        img = Image.new('RGB', (100, 100), color='red')
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        
        # Adjust size if needed
        content = img_bytes.getvalue()
        if len(content) < size_kb * 1024:
            # Pad with zeros if too small
            content += b'\x00' * (size_kb * 1024 - len(content))
        
        return content[:size_kb * 1024]  # Truncate if too large
    
    def create_oversized_file(self):
        """Create a file larger than 2MB"""
        return b'x' * (3 * 1024 * 1024)  # 3MB file
    
    def test_basic_health_check(self):
        """Test GET /api/ - Basic health check"""
        try:
            response = self.session.get(f"{self.api_url}/")
            if response.status_code == 200:
                data = response.json()
                if "message" in data and "version" in data:
                    self.log_test("Basic Health Check", True, f"Response: {data}")
                    return True
                else:
                    self.log_test("Basic Health Check", False, f"Missing expected fields in response: {data}")
            else:
                self.log_test("Basic Health Check", False, f"Status: {response.status_code}, Response: {response.text}")
        except Exception as e:
            self.log_test("Basic Health Check", False, f"Exception: {str(e)}")
        return False
    
    def test_detailed_health_check(self):
        """Test GET /api/health - Detailed health check with database connectivity"""
        try:
            response = self.session.get(f"{self.api_url}/health")
            if response.status_code == 200:
                data = response.json()
                if "status" in data and "database" in data:
                    db_connected = data.get("database") == "connected"
                    status_healthy = data.get("status") == "healthy"
                    self.log_test("Detailed Health Check", status_healthy and db_connected, 
                                f"Status: {data.get('status')}, DB: {data.get('database')}")
                    return status_healthy and db_connected
                else:
                    self.log_test("Detailed Health Check", False, f"Missing expected fields: {data}")
            else:
                self.log_test("Detailed Health Check", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Detailed Health Check", False, f"Exception: {str(e)}")
        return False
    
    def test_file_upload_valid_image(self):
        """Test POST /api/upload with a valid small image file"""
        try:
            # Create a small PNG image (under 2MB)
            img_content = self.create_test_image(50)  # 50KB
            
            files = {
                'file': ('test_image.png', img_content, 'image/png')
            }
            
            response = self.session.post(f"{self.api_url}/upload", files=files)
            
            if response.status_code == 200:
                data = response.json()
                if "upload_id" in data and "message" in data:
                    upload_id = data["upload_id"]
                    self.log_test("Valid Image Upload", True, f"Upload ID: {upload_id}")
                    return upload_id
                else:
                    self.log_test("Valid Image Upload", False, f"Missing fields in response: {data}")
            else:
                self.log_test("Valid Image Upload", False, f"Status: {response.status_code}, Response: {response.text}")
        except Exception as e:
            self.log_test("Valid Image Upload", False, f"Exception: {str(e)}")
        return None
    
    def test_file_upload_oversized(self):
        """Test POST /api/upload with oversized file (should reject with 413 error)"""
        try:
            # Create a file larger than 2MB
            large_content = self.create_oversized_file()
            
            files = {
                'file': ('large_file.png', large_content, 'image/png')
            }
            
            response = self.session.post(f"{self.api_url}/upload", files=files)
            
            if response.status_code == 413:
                self.log_test("Oversized File Upload", True, "Correctly rejected with 413 error")
                return True
            else:
                self.log_test("Oversized File Upload", False, 
                            f"Expected 413, got {response.status_code}: {response.text}")
        except Exception as e:
            self.log_test("Oversized File Upload", False, f"Exception: {str(e)}")
        return False
    
    def test_file_upload_unsupported_type(self):
        """Test POST /api/upload with unsupported file type"""
        try:
            # Create a text file (unsupported)
            text_content = b"This is a text file, not supported for deepfake detection"
            
            files = {
                'file': ('test.txt', text_content, 'text/plain')
            }
            
            response = self.session.post(f"{self.api_url}/upload", files=files)
            
            if response.status_code == 400:
                self.log_test("Unsupported File Type", True, "Correctly rejected unsupported file type")
                return True
            else:
                self.log_test("Unsupported File Type", False, 
                            f"Expected 400, got {response.status_code}: {response.text}")
        except Exception as e:
            self.log_test("Unsupported File Type", False, f"Exception: {str(e)}")
        return False
    
    def test_file_upload_no_file(self):
        """Test POST /api/upload without file (should return 422)"""
        try:
            response = self.session.post(f"{self.api_url}/upload")
            
            if response.status_code == 422:
                self.log_test("No File Upload", True, "Correctly rejected request without file")
                return True
            else:
                self.log_test("No File Upload", False, 
                            f"Expected 422, got {response.status_code}: {response.text}")
        except Exception as e:
            self.log_test("No File Upload", False, f"Exception: {str(e)}")
        return False
    
    def test_analysis_progress(self, upload_id):
        """Test GET /api/analysis/{upload_id} - Progress tracking"""
        if not upload_id:
            self.log_test("Analysis Progress", False, "No upload_id provided")
            return False
        
        try:
            response = self.session.get(f"{self.api_url}/analysis/{upload_id}")
            
            if response.status_code == 200:
                data = response.json()
                required_fields = ["upload_id", "status", "progress", "current_step"]
                if all(field in data for field in required_fields):
                    self.log_test("Analysis Progress", True, 
                                f"Status: {data['status']}, Progress: {data['progress']:.1%}")
                    return data
                else:
                    self.log_test("Analysis Progress", False, f"Missing required fields: {data}")
            else:
                self.log_test("Analysis Progress", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Analysis Progress", False, f"Exception: {str(e)}")
        return None
    
    def test_analysis_progress_invalid_id(self):
        """Test GET /api/analysis/{upload_id} with invalid upload_id (should return 404)"""
        try:
            fake_id = "invalid-upload-id-12345"
            response = self.session.get(f"{self.api_url}/analysis/{fake_id}")
            
            if response.status_code == 404:
                self.log_test("Invalid Upload ID Progress", True, "Correctly returned 404 for invalid ID")
                return True
            else:
                self.log_test("Invalid Upload ID Progress", False, 
                            f"Expected 404, got {response.status_code}")
        except Exception as e:
            self.log_test("Invalid Upload ID Progress", False, f"Exception: {str(e)}")
        return False
    
    def test_result_retrieval(self, upload_id, max_wait_time=30):
        """Test GET /api/result/{upload_id} - Result retrieval"""
        if not upload_id:
            self.log_test("Result Retrieval", False, "No upload_id provided")
            return False
        
        start_time = time.time()
        
        while time.time() - start_time < max_wait_time:
            try:
                response = self.session.get(f"{self.api_url}/result/{upload_id}")
                
                if response.status_code == 200:
                    data = response.json()
                    required_fields = ["id", "filename", "is_deepfake", "confidence_score", "deepfake_probability"]
                    if all(field in data for field in required_fields):
                        self.log_test("Result Retrieval", True, 
                                    f"Deepfake: {data['is_deepfake']}, Confidence: {data['confidence_score']:.2f}")
                        return data
                    else:
                        self.log_test("Result Retrieval", False, f"Missing required fields: {data}")
                        return None
                elif response.status_code == 202:
                    # Analysis still in progress, wait a bit
                    time.sleep(2)
                    continue
                else:
                    self.log_test("Result Retrieval", False, f"Status: {response.status_code}")
                    return None
                    
            except Exception as e:
                self.log_test("Result Retrieval", False, f"Exception: {str(e)}")
                return None
        
        self.log_test("Result Retrieval", False, f"Timeout after {max_wait_time}s")
        return None
    
    def test_result_invalid_id(self):
        """Test GET /api/result/{upload_id} with invalid upload_id (should return 404)"""
        try:
            fake_id = "invalid-result-id-12345"
            response = self.session.get(f"{self.api_url}/result/{fake_id}")
            
            if response.status_code == 404:
                self.log_test("Invalid Upload ID Result", True, "Correctly returned 404 for invalid ID")
                return True
            else:
                self.log_test("Invalid Upload ID Result", False, 
                            f"Expected 404, got {response.status_code}")
        except Exception as e:
            self.log_test("Invalid Upload ID Result", False, f"Exception: {str(e)}")
        return False
    
    def test_detection_history(self):
        """Test GET /api/history - Detection history"""
        try:
            response = self.session.get(f"{self.api_url}/history")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    self.log_test("Detection History", True, f"Retrieved {len(data)} history records")
                    return data
                else:
                    self.log_test("Detection History", False, f"Expected list, got: {type(data)}")
            else:
                self.log_test("Detection History", False, f"Status: {response.status_code}")
        except Exception as e:
            self.log_test("Detection History", False, f"Exception: {str(e)}")
        return None
    
    def test_complete_workflow(self):
        """Test the complete deepfake detection workflow"""
        logger.info("🚀 Starting complete workflow test...")
        
        # 1. Upload a file
        upload_id = self.test_file_upload_valid_image()
        if not upload_id:
            self.log_test("Complete Workflow", False, "Failed at upload step")
            return False
        
        # 2. Track progress
        progress_data = None
        for i in range(10):  # Try up to 10 times
            progress_data = self.test_analysis_progress(upload_id)
            if progress_data and progress_data.get('status') == 'completed':
                break
            elif progress_data and progress_data.get('status') == 'failed':
                self.log_test("Complete Workflow", False, "Analysis failed")
                return False
            time.sleep(2)  # Wait 2 seconds between checks
        
        # 3. Get final result
        result_data = self.test_result_retrieval(upload_id, max_wait_time=20)
        if result_data:
            self.log_test("Complete Workflow", True, "Successfully completed full workflow")
            return True
        else:
            self.log_test("Complete Workflow", False, "Failed to get final result")
            return False
    
    def run_all_tests(self):
        """Run all API tests"""
        logger.info("🧪 Starting Deepfake Detection API Tests")
        logger.info(f"🌐 Testing API at: {self.api_url}")
        
        # Basic connectivity tests
        logger.info("\n📡 Testing Basic Connectivity...")
        self.test_basic_health_check()
        self.test_detailed_health_check()
        
        # File upload tests
        logger.info("\n📁 Testing File Upload Scenarios...")
        self.test_file_upload_oversized()
        self.test_file_upload_unsupported_type()
        self.test_file_upload_no_file()
        
        # Error handling tests
        logger.info("\n🚨 Testing Error Handling...")
        self.test_analysis_progress_invalid_id()
        self.test_result_invalid_id()
        
        # Database integration test
        logger.info("\n🗄️ Testing Database Integration...")
        self.test_detection_history()
        
        # Complete workflow test
        logger.info("\n🔄 Testing Complete Workflow...")
        self.test_complete_workflow()
        
        # Print summary
        self.print_test_summary()
    
    def print_test_summary(self):
        """Print a summary of all test results"""
        logger.info("\n" + "="*60)
        logger.info("📊 TEST SUMMARY")
        logger.info("="*60)
        
        passed = sum(1 for result in self.test_results if result['success'])
        total = len(self.test_results)
        
        logger.info(f"Total Tests: {total}")
        logger.info(f"Passed: {passed}")
        logger.info(f"Failed: {total - passed}")
        logger.info(f"Success Rate: {passed/total*100:.1f}%")
        
        logger.info("\n📋 Detailed Results:")
        for result in self.test_results:
            status = "✅" if result['success'] else "❌"
            logger.info(f"{status} {result['test']}")
            if result['details'] and not result['success']:
                logger.info(f"   └─ {result['details']}")
        
        logger.info("="*60)
        
        return passed, total

def main():
    """Main test execution"""
    # Get backend URL from environment or use default
    backend_url = "https://570c248f-f0ec-4342-8862-19110e383d46.preview.emergentagent.com"
    
    logger.info(f"🎯 Deepfake Detection API Testing")
    logger.info(f"🌐 Backend URL: {backend_url}")
    
    # Create tester instance and run tests
    tester = DeepfakeAPITester(backend_url)
    tester.run_all_tests()
    
    passed, total = tester.print_test_summary()
    
    # Return exit code based on results
    if passed == total:
        logger.info("🎉 All tests passed!")
        return 0
    else:
        logger.error(f"💥 {total - passed} tests failed!")
        return 1

if __name__ == "__main__":
    exit(main())