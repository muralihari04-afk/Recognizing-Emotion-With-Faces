# Real-Time Facial Emotion Recognition

Short Python scripts that read a live video feed and label the emotion shown on each detected face. They use OpenCV for the video and display, and the open-source `facial_emotion_recognition` library with its pre-trained model for the recognition. The video can come from a laptop webcam or from a phone camera over Wi-Fi.

I did not train the model. This project is about setting up and running an existing pre-trained model on live video.

## Features

- Live webcam capture with OpenCV
- Emotion labels drawn on each detected face by the library's pre-trained model
- A second version that takes its video from a phone camera over the local network
- Runs on the CPU, so no graphics card is needed

## Files

| File | What it does | Quit with |
|---|---|---|
| `emotion.py` | Webcam feed with emotion recognition | `Esc` |
| `emotion_with_ip.py` | Phone camera feed with emotion recognition | `Esc` |
| `ip.py` | Shows the phone camera feed only, to test the connection | `q` |

## How It Works

### Webcam version (`emotion.py`)

1. Loads the library's `EmotionRecognition` model on the CPU.
2. Opens the default webcam (`cv2.VideoCapture(0)`).
3. For every frame, calls `recognise_emotion(frame, return_type='BGR')`, which returns the frame with the detected faces and their emotions drawn on it.
4. Shows the result in a window until `Esc` is pressed, then releases the camera.

### Phone camera version (`emotion_with_ip.py` and `ip.py`)

1. A camera app on the phone serves still images at an address like `http://YOUR_PHONE_IP:8080/shot.jpg`.
2. The script requests that image in a loop, decodes it with OpenCV, runs the emotion recogniser on it (`emotion_with_ip.py` only), resizes it to 450 pixels wide and shows it.
3. Use `ip.py` first to check that the phone feed works, then run `emotion_with_ip.py`.

### Problem: the library would not load

Creating `EmotionRecognition` failed with this error, raised while the library's face detector (`MTCNN` from `facenet-pytorch`) loaded its model file:

```text
_pickle.UnpicklingError: Cannot use `weights_only=True` with a checkpoint that is not in the zipfile format
```

**Cause:** PyTorch 2.6 changed `torch.load` to use a safer `weights_only=True` mode by default, and the detector's model file is in an older format that this mode cannot read.

**Fix:** the scripts set the environment variable `TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD` to `1` only while the models load, and remove it straight afterwards.

**Security trade-off:** loading old-format model files can run code hidden inside them. Only use this setting for model files you trust, such as the ones installed with the library, and keep it switched on for as short a time as possible.

## Requirements

- Python 3
- A webcam, or a phone running a camera app that serves still images over Wi-Fi
- `opencv-python`, `numpy`, `imutils`
- `facial-emotion-recognition` (the library uses PyTorch; see its documentation if the install needs extra steps)

## Installation

```bash
git clone https://github.com/muralihari04-afk/Recognizing-Emotion-With-Faces.git
cd Recognizing-Emotion-With-Faces
pip install opencv-python numpy imutils facial-emotion-recognition
```
## Usage

1. Open a terminal in the project folder.
2. **Webcam:** run `python emotion.py`.
3. **Phone camera:**
   1. Install this app called IP webcam in your phone
   2. After installing, Go into the app and click on the local broadcasting, and Start server which can be found in the three dots the top right side corner
   3. There will be three dots, click on it and one option called "Copy ip" and paste the address on the code under the variable called url
   4. Important: make sure to start the server. 
   5. Open `ip.py` and `emotion_with_ip.py` and change the `url` line to your phone's address.
   6. Run `python ip.py` to check the feed, then `python emotion_with_ip.py`.
5. Face the camera. Detected faces are labelled with their emotions.


## Testing

I tested the recogniser with my own face and with photos of different expressions shown on my phone. It labelled my face Neutral, an angry face in a photo Angry, and a crying baby in a photo Sad. This was an informal test with a few images, not a measurement of accuracy.

## Security and Privacy

- The scripts do not save or upload any images. They only display the processed video on your screen.
- The phone camera address has no password unless you set one in the camera app, so anyone on the same Wi-Fi could view the feed while the app is running. Turn on a password in the app, use a network you trust, and stop the camera app when you are finished.
- The repository uses a placeholder address instead of my real network address.

## Project Structure

```
.
├── emotion.py             # Webcam feed with emotion recognition
├── emotion_with_ip.py     # Phone camera feed with emotion recognition
├── ip.py                  # Phone camera feed only (connection test)
└── README.md
```

## Limitations

- The emotion model comes from the library, and I have not measured its accuracy.
- Results depend on lighting, camera quality, and how clearly the face is visible.
- Facial expressions are only a rough guide to how someone feels, so the labels should not be treated as facts about a person.
- The phone camera version requests one still image at a time, so its speed depends on the Wi-Fi connection.
- The scripts do not handle errors such as a missing camera or an unreachable phone address.

## Future Improvements

- Add error handling and a timeout for a missing camera or an unreachable phone
- Take the camera address as a command-line option instead of editing the code
- Record the detected emotions with timestamps and chart them
- Compare this library with another emotion model, or fine-tune a model on my own data

## Acknowledgements

Emotion recognition is provided by the open-source `facial_emotion_recognition` library and its pre-trained model. See its page on PyPI for the author and licence.

[ADD: list any tutorials, courses or other sources you learned from, or delete this line.]

## Author

**Murali Hariharan**
- GitHub: [muralihari04-afk](https://github.com/muralihari04-afk)
- LinkedIn: [Murali Hariharan](https://www.linkedin.com/in/murali-hariharan-01299b257)
