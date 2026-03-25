

## Files and Directories

- **`dataset/`**: Contains the `crop_recommendation.csv` dataset.
- **`images/crops/`**: Contains images of the recommended crops.
- **`models/`**: Directory where model files are stored after training.
- **`nav/`**: Contains navigation modules for the Streamlit application.
  - **`home.py`**: Home page of the application.
  - **`predict.py`**: Prediction page for recommending crops.
  - **`visualize.py`**: Visualization page for displaying model metrics and visualizations.
- **`app.py`**: Main entry point for the Streamlit application.
- **`train_model.py`**: Script for training and saving machine learning models.
- **`database.py`**: Handles logging predictions to the database.
- **`requirements.txt`**: Lists required Python packages for the project.
- **`README.md`**: Project documentation file.


After training the models, the metrics are as follows:

- **Logistic Regression**
  - Accuracy: `95.42%`
  - Precision: `96.04%`
  - R^2 Score: `89.67`
  
- **Decision Tree**
  - Accuracy: `98.63%`
  - Precision: `98.71%`
  - R^2 Score: `96.20`
  
- **Random Forest**
  - Accuracy: `99.24%`
  - Precision: `99.34%`
  - R^2 Score: `97.3`
