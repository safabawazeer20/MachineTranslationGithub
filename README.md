# MachineTranslationGithub


Deployment Note: The project was prepared for online deployment and uploaded to GitHub. I attempted deployment on both Render and Railway. However, due to issues related to the large translator.keras model file (Git LFS handling and hosting platform limitations), the online deployment was not completed successfully. The application runs correctly locally using Docker.

## 1. Describe what your model does:
   
This project is an English-to-French Neural Machine Translation (NMT) application. The model translates English sentences into French using a deep learning model trained on a parallel English–French dataset.

The application provides a simple web interface built with Flask, where users can enter an English sentence and receive the corresponding French translation. The trained model is loaded from a `.keras` file and performs translation in real time.


## 2. Running the Application with Docker

### Prerequisites

- Docker Desktop installed
- Git installed

### Clone the Repository

```bash
git clone https://github.com/safabawazeer20/MachineTranslation.git
cd MachineTranslation
```

### Build the Docker Image

```bash
docker build -t machine-translation .
```

### Run the Docker Container

```bash
docker run -p 5001:5001 machine-translation
```

### Open the Application

Open your web browser and navigate to:


http://127.0.0.1:5001


The application will be available through this address.



   ## 3. How to Use the Interface

The application can be launched using either **Docker** or **Python**.

### Option 1: Run with Docker

1. Build the Docker image.
2. Run the Docker container.
3. Open your web browser and navigate to `http://127.0.0.1:5001`.

### Option 2: Run with Python

1. Open a terminal in the project directory.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Flask application:
   ```bash
   python app.py
   ```
4. Open your web browser and navigate to `http://127.0.0.1:5001`.

### Using the Application

1. Enter an English sentence into the input field.
2. Click the **Translate** button.
3. The translated French sentence will be displayed on the page.

### Example

**Input:**
```
Hello, how are you?
```

**Output:**
```
Bonjour, comment allez-vous ?

```
## 4. Known Issues and Limitations


- The model is designed to translate **English to French** only.
- Translation quality depends on the training data and may be less accurate for long, complex, or uncommon sentences.
- The application is intended for educational purposes and is not suitable for professional translation tasks.
- The trained model (`translator.keras`) is relatively large, which can make deployment on some free cloud hosting platforms challenging due to storage or memory limitations.
- I attempted to deploy the application on platforms such as Render and Railway. Although the project runs successfully locally using Docker, I encountered deployment issues related to the large model file and hosting platform limitations.

## 5. Application Preview
The following screenshot shows the English-to-French translation interface in action.

![Application Preview](app_preview.png)

