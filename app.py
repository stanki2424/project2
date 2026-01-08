model - MLPClassifier(
)
hidden_layer_sizes-(100,),
max_iter-100,
random_state-42
model.fit(X_train, y_train)
return model
except Exception as e:
st.error(f"Model loading error: {e}")
return None
model = load_model()
if model is None:
else:
st.warning("Could not load model. Using fallback recognition.")
st.success("Model loaded successfully!")
# File uploader
uploaded_file- st.file_uploader("Choose an image file", type-["png", "jpg", "jpeg"])
if uploaded_file is not None:
# Display the uploaded image
image
Image.open(uploaded_file)
st.image(image, caption='Uploaded Image', use_column_width=True)# Process the image
try:
# Convert to grayscale and resize to 8x8
img_grayimage.convert('L')
img_resized img_gray.resize((8, 8))
# Convert to numpy array and invert if needed img_array = = np.array(img_resized)
# If background is dark, invert if np.mean(img_array) > 128:
img_array = 255 - img_array
# Normalize like the training data
img_array / 16.0
img_array
img_flat
img_array.flatten().reshape(1, -1)
if model is not None:
else:
# Make prediction
prediction = model.predict(img_flat)[0] st.write(f"## Prediction: **{prediction}**")
# Show probabilities
probs = model.predict_proba (img_flat)[0]
st.write("### Probabilities:")
for i, prob in enumerate(probs):
st.write(f"Digit {i}: {prob:.2%}")
else:
# Fallback: simple threshold-based recognition
st.write("## Using fallback recognition")
# Simple heuristic based on pixel intensity
digit guess = np.argmax(np.sum(img_array.reshape(8, 8), axis=0)) % 10 st.write(f"Estimated digit: **{digit_guess}**")
except Exception as e:
st.error("Error processing image: {e}")
# Instructions
st.sidebar.header("Instructions")
st.sidebar.write("""
1. Upload an image of a handwritten digit (0-9)
2. The image will be resized to 8x8 pixels
3. AI model will predict the digit
4. For best results:
- White background
- Black digit
- Centered digit Minimal noise
""")
