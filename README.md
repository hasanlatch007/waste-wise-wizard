# Waste Wise Wizard

An automated smart trash can that uses computer vision to identify waste and communicate the result to a physical sorting system.

Waste Wise Wizard was developed as a team project at KdG University of Applied Sciences and Arts. The complete system combined an AI image classifier, a FastAPI server, database processing and hardware responsible for physically sorting waste into the correct compartment.

This repository contains the Python, AI and API components of the system.

## How It Works

The overall workflow of the system was:

1. An image of the waste is captured by the physical system.
2. The image is sent to the FastAPI server.
3. A trained Keras model processes the image.
4. The model classifies the object as:
   - Metal
   - Plastic
   - Trash
5. The API returns the classification result to the physical system.
6. The trash can uses the result to move the waste into the appropriate compartment.

The goal was to create a trash can capable of automatically detecting and sorting waste with minimal user interaction.

## AI Waste Classification

The image classifier was developed using Keras and TensorFlow.

Images are converted to grayscale and resized to 180 x 180 pixels before being passed to the model.

The neural network contains:

- Image rescaling
- Random image flipping
- Random rotation
- Random zoom
- Convolutional layers
- Max pooling
- Dropout
- Dense layers

The model was trained to classify waste into three categories:

- Metal
- Plastic
- Trash

The training pipeline uses an 80/20 training and validation split and tracks both model accuracy and loss during training.

## API

FastAPI is used as the communication layer between the AI model and the rest of the system.

### Test Connection

`GET /test_connection`

Used to verify that the server is available.

### Upload Image

`POST /upload_image/`

Accepts an image from the physical system.

The API:

1. Saves the received image temporarily.
2. Passes it to the trained AI model.
3. Determines the predicted waste category.
4. Converts the prediction into a value that can be understood by the rest of the system.
5. Removes the temporary image.
6. Returns the result.

The classification values correspond to:

- `0` = Metal
- `1` = Plastic
- `2` = Trash

## Data Analysis and Predictions

The project also contains functionality for analysing usage data stored in PostgreSQL.

Waste disposal actions are retrieved from the database and used to calculate information such as:

- Number of disposed items
- Estimated remaining bin capacity
- Average waste activity
- Plastic usage
- Other waste usage

An ARIMA time series model is also used to generate short term predictions based on historical waste data.

The generated calculations can then be stored back into PostgreSQL.

## Project Structure

### `api/api.py`

FastAPI application responsible for receiving images, executing predictions and exposing the calculation functionality.

### `ai/aicompiler.py`

Creates and trains the waste classification neural network.

### `ai/prediction.py`

Loads the trained Keras model and performs predictions on incoming images.

### `py/predict_data_off_dB.py`

Retrieves waste activity from PostgreSQL, calculates bin usage information and performs ARIMA forecasting.

### `main.py`

Starts the FastAPI application using Uvicorn.

## Running the API

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Start the server:

```bash
python main.py
```

The application runs using Uvicorn on port `5000`.

The API documentation can then be accessed through FastAPI's automatically generated Swagger interface.

## Technologies

- Python
- FastAPI
- TensorFlow
- Keras
- Computer Vision
- Convolutional Neural Networks
- PostgreSQL
- psycopg2
- Pandas
- Statsmodels
- ARIMA
- NumPy
- Matplotlib
- Uvicorn
- REST APIs

## Team

### Team 8

- Milan Van Rijckeghem
- Mats op de Beeck
- Willem Schillemans
- Hasan Latch
- Simran Karki

### Code

The software implementation was primarily developed by:

- Hasan Latch
- Milan Van Rijckeghem
- Simran Karki

Code review was performed by Mats op de Beeck.

## Project Context

Waste Wise Wizard was developed as a university team project during the Applied Computer Science programme at KdG University of Applied Sciences and Arts.

The project brought together several areas of software and AI engineering:

- Machine learning
- Computer vision
- Backend API development
- Database integration
- Time series analysis
- Hardware and software communication
- Physical automation

The result was a prototype smart trash can capable of detecting the type of waste and automatically directing it to the appropriate compartment.

Archived university project.