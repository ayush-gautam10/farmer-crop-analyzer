# API Testing Guide

This guide shows how to test the backend API endpoints.

## Using Swagger UI (Recommended for Beginners)

1. **Start Backend**:
   ```bash
   cd backend
   python main.py
   ```

2. **Open Swagger UI**:
   - Go to: `http://localhost:8000/docs`
   - All endpoints with descriptions appear here
   - Click "Try it out" to test endpoints
   - View request/response in real-time

## Using cURL (Command Line)

### Test Health Check
```bash
curl http://localhost:8000/api/health
```

### Test Model Info
```bash
curl http://localhost:8000/api/model-info
```

### Upload Image and Analyze
```bash
curl -X POST \
  -H "Content-Type: multipart/form-data" \
  -F "file=@path/to/image.jpg" \
  -F "language=en" \
  http://localhost:8000/api/analyze
```

### Create Farmer Profile
```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Raj Kumar",
    "email": "raj@example.com",
    "village": "Harohalli",
    "district": "Kanakapura",
    "state": "Karnataka",
    "language": "kn"
  }' \
  http://localhost:8000/api/farmers
```

## Using Python Requests

### Test Image Analysis
```python
import requests
import json

# Prepare file
with open('tomato_leaf.jpg', 'rb') as f:
    files = {'file': f}
    params = {'language': 'en'}
    
    # Send request
    response = requests.post(
        'http://localhost:8000/api/analyze',
        files=files,
        params=params
    )
    
    # Print response
    print(json.dumps(response.json(), indent=2))
```

### Create Farmer Profile
```python
import requests

farmer_data = {
    "name": "Raj Kumar",
    "email": "raj@example.com",
    "phone": "9876543210",
    "village": "Harohalli",
    "district": "Kanakapura",
    "state": "Karnataka",
    "farm_size": 2.5,
    "primary_crops": ["tomato", "chili"],
    "language": "kn"
}

response = requests.post(
    'http://localhost:8000/api/farmers',
    json=farmer_data
)

print(response.json())
```

### Get Farmer Profile
```python
farmer_id = "123"  # From creation response
response = requests.get(f'http://localhost:8000/api/farmers/{farmer_id}')
print(response.json())
```

### Get Diagnosis History
```python
farmer_id = "123"
response = requests.get(f'http://localhost:8000/api/farmers/{farmer_id}/diagnoses')
print(response.json())
```

## Using REST Client Extension

Create `test-api.http` file:

```http
@baseUrl = http://localhost:8000
@language = en

### Health Check
GET @baseUrl/api/health

### Get Model Info
GET @baseUrl/api/model-info

### Analyze Image (Upload File)
POST @baseUrl/api/analyze
Content-Type: multipart/form-data; boundary=----WebKitFormBoundary

------WebKitFormBoundary
Content-Disposition: form-data; name="file"; filename="test.jpg"
Content-Type: image/jpeg

< ./test_image.jpg
------WebKitFormBoundary
Content-Disposition: form-data; name="language"

en
------WebKitFormBoundary--

### Create Farmer
POST @baseUrl/api/farmers
Content-Type: application/json

{
  "name": "Raj Kumar",
  "email": "raj@example.com",
  "phone": "9876543210",
  "village": "Harohalli",
  "district": "Kanakapura",
  "state": "Karnataka",
  "language": "kn"
}

### List Farmers
GET @baseUrl/api/farmers?skip=0&limit=10

### Get Diagnoses
GET @baseUrl/api/diagnoses?skip=0&limit=50

### Get Statistics
GET @baseUrl/api/statistics
```

Right-click on any request and select "Send Request".

## Using Postman

### Import API
1. Download Postman: https://www.postman.com/downloads/
2. Open Postman
3. Create new request
4. Set method and URL
5. Add form/JSON data
6. Click Send

### Example: Analyze Image
1. **Method**: POST
2. **URL**: `http://localhost:8000/api/analyze`
3. **Body Tab**: Form-data
4. **Add Field**:
   - Key: `file` | Type: File | Value: Select image
   - Key: `language` | Type: Text | Value: `en`
5. **Send**

## Response Examples

### Successful Analysis Response
```json
{
  "disease_name": "Early Blight",
  "disease_id": "early_blight",
  "confidence": 0.92,
  "severity": "high",
  "description": "Early blight is a fungal disease caused by Alternaria solani...",
  "symptoms": [
    "Brown spots with concentric rings on lower leaves",
    "Yellow halo around the spots"
  ],
  "treatment": "Remove infected leaves immediately. Apply fungicides...",
  "prevention": "Avoid overhead watering. Maintain proper spacing...",
  "is_healthy": false,
  "timestamp": "2024-01-15T10:30:00.000Z",
  "image_filename": "tomato_leaf.jpg",
  "language": "en"
}
```

### Healthy Crop Response
```json
{
  "disease_name": "Healthy Crop",
  "disease_id": "healthy",
  "confidence": 0.98,
  "severity": "none",
  "description": "The crop shows no visible signs of disease...",
  "symptoms": [],
  "treatment": "Continue regular maintenance...",
  "prevention": "Maintain good agricultural practices...",
  "is_healthy": true,
  "timestamp": "2024-01-15T10:35:00.000Z",
  "image_filename": "healthy_crop.jpg",
  "language": "en"
}
```

### Farmer Profile Response
```json
{
  "farmer_id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Raj Kumar",
  "email": "raj@example.com",
  "phone": "9876543210",
  "village": "Harohalli",
  "district": "Kanakapura",
  "state": "Karnataka",
  "farm_size": 2.5,
  "primary_crops": ["tomato", "chili", "cotton"],
  "language": "kn",
  "phone_notifications": false,
  "created_at": "2024-01-15T10:00:00",
  "updated_at": "2024-01-15T10:00:00"
}
```

## Common Errors and Solutions

### Error: Connection Refused
- **Cause**: Backend not running
- **Solution**: Start backend with `python main.py`

### Error: CORS Error
- **Cause**: Frontend and backend on different ports
- **Solution**: Check CORS settings in `backend/config.py`

### Error: File Too Large
- **Cause**: Image exceeds 10MB
- **Solution**: Compress image before upload

### Error: Invalid File Format
- **Cause**: File is not JPG, PNG, or WebP
- **Solution**: Convert image to supported format

## Performance Testing

### Test Multiple Images
```python
import requests
import time
import os

image_dir = "test_images"
times = []

for image_file in os.listdir(image_dir):
    start = time.time()
    
    with open(f"{image_dir}/{image_file}", 'rb') as f:
        response = requests.post(
            'http://localhost:8000/api/analyze',
            files={'file': f}
        )
    
    elapsed = time.time() - start
    times.append(elapsed)
    
    print(f"{image_file}: {elapsed:.2f}s")

print(f"Average: {sum(times)/len(times):.2f}s")
```

## API Documentation

Full API documentation available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`
