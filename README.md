# HearMe  
Real-Time Speech Emotion Recognition on Nano 33 BLE Sense
https://studio.edgeimpulse.com/studio/884003
--- 
## Repository Structure

- `edge-impulse-sdk/`  
  Edge Impulse inference SDK

- `model-parameters/`  
  Model configuration and metadata

- `tflite-model/`  
  Quantized TensorFlow Lite model

- `CMakeLists.txt`  
  Build configuration for C/C++ inference

- `web_interface.py`  
  Python-based live visualization interface

---
## Getting Started

Please refer to the following documentation to learn how to use this library:

* Deploy model as a C++ library: https://docs.edgeimpulse.com/docs/deploy-your-model-as-a-c-library
* Running impulse locally: https://docs.edgeimpulse.com/docs/running-your-impulse-locally-1
* C++ Inference SDK Library API Reference: https://docs.edgeimpulse.com/reference/inferencing-sdk
---

HearMe is a real-time speech to emotion recognition system that classifies human emotions directly from voice. I built the project focusing on understanding emotional tone rather than spoken words, and on running the entire pipeline on Arduino board.

---

## Project Idea

Most existing emotion recognition systems rely heavily on text analysis or facial expressions. These approaches break down in situations where:
- Only audio is available
- Privacy is a concern
- The system must run locally on low-power hardware(This is something I noticed while working with the Arduino as its camera was not at all clear and would fail for such classification.)

The main question was - 
> *Can a machine understand emotion just from how something is said, not what is said?*

HearMe answers this by focusing entirely on speech tone, energy, and intensity, and by deploying the model on an embedded device instead of cloud.

---

## System Implementation

### Dataset Creation

The dataset was entirely self-collected. I recorded my voice samples using an Arduino Nano 33 BLE Sense with its onboard microphone. All recordings consist of raw audio only and do not include any additional sensor data. Each recording is approximately 2 to 3 seconds long.

I recorded a total of 250 audio samples, with 50 samples per emotion class, balancing the dataset. To ensure that the model learned emotional characteristics rather than specific words, I used the same set of spoken phrases across all emotion categories. 
I recorded all recordings in an indoor environment so that there's no background noise.

### Dataset Details

- Total samples: 250
- Samples per emotion: 50
- Emotion classes:
  - Angry
  - Fear
  - Happy
  - Sad
  - No Emotions (silence or neutral speech)

### Feature Extraction

After data collection and labeling, I performed feature extraction using Mel filterbank energy (MFE). I also tried MFCC features, but it didn't perform well for emotion classification. Since the goal was to capture emotion-related information such as energy variation, pitch intensity, and prosodic patterns rather than speech content, I went with MFE.

MFE preserved energy distribution across frequency bands, which proved to be more effective for distinguishing emotions compared to MFCC, which focuses more on phonetic characteristics.

### Model Training

At this stage, I started working with my lab partner and we decided to use the extracted MFE features to train a convolutional neural network (CNN). We selected a lightweight 1D CNN architecture after experimenting with different combinations of parameters. Since our dataset was small, 2D CNNs showed signs of overfitting.

We split the dataset into training and testing sets using the standard 80:20 split. We monitored model performance during training using validation accuracy and loss to evaluate generalization.

### Deployment and Live Inference

After training, we optimized the model using **int8 quantization**.
This reduced model size, lowered memory and compute requirements, and preserved accuracy with minimal degradation. Then we deployed it onto the Arduino Nano 33 BLE Sense using the Edge Impulse deployment workflow.

For live testing and demonstration, we streamed the prediction outputs generated on Arduino through serial output and visualized it using a Python-based web interface(Streamlit). This interface displayed real-time emotion predictions and I also have a demo of the working - [https://drive.google.com/file/d/1xqn7UKyiBbUTUT6zT8ummm5GGz3b3oGn/view]

---

### Evaluation Results

- Validation accuracy: approximately 92.7%
- Validation loss: approximately 0.24

The model performed consistently across all emotion classes, with particularly strong results for silence and fear detection.

--- 

## Feature Extraction: Choosing MFE Over MFCC

At an early stage, I tested MFCC features since MFCCs are widely used in speech recognition, but I noticed that they tend to emphasize phonetic and linguistic content.

So for this project, that was not ideal.

Mel-filterbank Energy (MFE) features advantages:
- They capture energy patterns across frequency bands
- They better represent pitch variation and intensity
- They align more closely with emotional expression
- They are natively supported and optimized in Edge Impulse

Switching to MFE showed significantly better performance for classification.

---
### Interface Details

- Read live inference output from the Arduino
- Displayed emotion probabilities visually
- Updated in real time as the user spoke

This interface was especially useful during live demonstration in the class, where seeing the probabilities change in real time helped us explain the model’s decisions.

---

## Key Takeaways

- This project confirmed that emotional tone in speech is sufficient for emotion recognition, even without relying on the actual words being spoken.
- Most of the meaningful improvement came from how the audio was represented, rather than from increasing model complexity.
- Once the feature extraction was set up correctly, a relatively simple model was enough to work reliably on the Arduino.
- Having a live visualization made testing and presenting the system much easier, since it allowed the model’s behavior to be observed and explained in real time.

---

## Future Improvements

Future improvements could include:
- Data augmentation to increase robustness
- Emotion intensity estimation instead of fixed classes
- Multimodal emotion recognition
- Better noise handling for real-world environments

---

