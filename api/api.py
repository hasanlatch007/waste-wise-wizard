from fastapi import FastAPI, HTTPException, File, UploadFile
import os
import shutil
from ai.prediction import predict
from py.predict_data_off_dB import predict_data

app = FastAPI()


@app.get("/test_connection")
def test():
    return 200


@app.post("/upload_image/")
async def create_upload_jpeg(file: UploadFile = File(...)):
    custom_labels = ["metal", "plastic", "trash"]
    try:
        # Get the current working directory
        cwd = os.getcwd()

        # Save the file to the current working directory
        file_path = os.path.join(cwd, "resources\\received_pictures\\" + file.filename)

        with open(file_path, "wb") as image_file:
            shutil.copyfileobj(file.file, image_file)

        prediction = predict(file_path)
        response = custom_labels.index(prediction)
        os.remove(file_path)

        return response

    except Exception as e:
        return {"error": str(e)}


@app.post("/predict_data_off_dB")
def predict_data_off_dB():
    predict_data()
