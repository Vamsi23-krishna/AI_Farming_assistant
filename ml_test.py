from ml_model import predict_crop

crop, confidence = predict_crop(
    90, 42, 43,     # N, P, K
    25, 80,         # temperature, humidity
    6.5, 200        # pH, rainfall
)

print("Predicted Crop:", crop)
print("Confidence:", confidence)