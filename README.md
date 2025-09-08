# Dog Breed Classification Project

## Project Overview

This project is designed to classify pet images as dogs or non-dogs, and to identify the breed of dogs using Convolutional Neural Networks (CNNs). The project leverages three popular CNN architectures: **ResNet**, **AlexNet**, and **VGG**. The goal is to correctly classify which images are of dogs and which are not, and to accurately identify dog breeds for images that contain dogs.

The project includes:

* Image processing and labeling.
* Classification using pre-trained CNN models.
* Performance evaluation including statistics and misclassifications.
* Support for batch processing and testing on uploaded images.

---

## Project Objectives

1. **Identify Dogs vs. Non-Dogs:** Accurately determine if a pet image is of a dog.
2. **Classify Dog Breeds:** Correctly classify the breed for dog images.
3. **Evaluate Model Performance:** Calculate statistics for correct classifications, breed accuracy, and misclassifications.
4. **Batch Processing:** Run the program efficiently across multiple CNN architectures.

---

## Project Structure

```
project/
│
├─ pet_images/                # Folder containing 40 test images
├─ uploaded_images/           # Optional folder for user-uploaded images
├─ dognames.txt               # List of all dog breeds
├─ check_images.py            # Main program for processing and classification
├─ print_results.py           # Module for printing results and misclassifications
├─ adjust_results4_isadog.py  # Module for classifying images as dogs or not
├─ calculates_results_stats.py # Module for calculating statistics
├─ run_models_batch.sh        # Script to run batch processing on all CNN models
└─ README.md                  # This file
```

---

## Usage

### 1. Run the program with default settings:

```bash
python check_images.py
```

This will use:

* Directory: `pet_images/`
* Model architecture: `vgg`
* Dog names file: `dognames.txt`

---

### 2. Custom arguments:

```bash
python check_images.py --dir uploaded_images/ --arch resnet --dogfile dognames.txt
```

* `--dir`: Path to folder containing images. Default: `pet_images/`
* `--arch`: CNN model architecture to use. Options: `resnet`, `alexnet`, `vgg`. Default: `vgg`
* `--dogfile`: Text file containing dog breed names. Default: `dognames.txt`

---

### 3. Batch Processing

Run the shell script to classify images using all three CNN models:

```bash
sh run_models_batch.sh
```

Output files:

* `resnet_pet-images.txt`
* `alexnet_pet-images.txt`
* `vgg_pet-images.txt`

---

## Modules Description

### 1. `check_images.py`

* Main program that orchestrates image classification.
* Calls functions for labeling, classifying, adjusting results, calculating statistics, and printing results.

### 2. `get_pet_labels()`

* Reads filenames and extracts pet image labels.
* Returns a dictionary with filenames as keys and pet labels as values.

### 3. `classifier()`

* Classifies an image using the selected CNN model.
* Returns the predicted label(s).

### 4. `adjust_results4_isadog.py`

* Reads `dognames.txt` to determine which labels correspond to dogs.
* Updates results dictionary with dog/non-dog flags.

### 5. `calculates_results_stats.py`

* Computes counts and percentages of correct classifications.
* Metrics include correct dog classifications, breed accuracy, and matches.

### 6. `print_results.py`

* Prints a summary of statistics.
* Optionally displays misclassified dogs and breeds.

---

## Results & Performance

* All three CNN models were evaluated using 40 pet images.
* **VGG** achieved the highest overall accuracy in classifying both dogs vs non-dogs and dog breeds.
* Misclassified dogs and breeds can be optionally printed for analysis.

---

## How to Evaluate

* Ensure `dognames.txt` is correctly formatted (one dog breed per line).
* Check console output for overall counts and percentages.
* Optionally review misclassified dogs and breeds to debug classifier performance.

---

## Notes

* Images should be JPEG format with `.jpg` extension.
* Pet and classifier labels are converted to lowercase and stripped of extra whitespace for consistent matching.
* The program is designed to be modular, allowing easy swapping of CNN models or updating image directories.

---

## Example Output

```
*** Results Summary for CNN Model Architecture: VGG ***

Number of Images          : 40
Number of Dog Images      : 26
Number of 'Not-a' Dog Images: 14

Percentage Statistics:
pct_correct_dogs          : 100.0%
pct_correct_breed         : 93.3%
pct_correct_notdogs       : 100.0%
pct_match                 : 95.0%

Misclassified Dogs:
Pet: cat                Classifier: golden retriever

Misclassified Breeds of Dogs:
Pet: beagle             Classifier: walker hound
```

---
