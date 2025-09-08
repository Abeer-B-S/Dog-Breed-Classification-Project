#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/classify_images.py
#                                                                             
# PROGRAMMER: Abeer Bassam Saleh
# DATE CREATED: 3/11/2024 

from classifier import classifier 

def classify_images(images_dir, results_dic, model):
    
    for filename in results_dic: 
        # Get the full path of the image 
        image_path = f"{images_dir}/{filename}" 
        # Classify the image using the classifier function and the provided model 
        classifier_label = classifier(image_path, model).lower().strip() 
        # Get the pet label from results_dic 
        pet_label = results_dic[filename][0] 
        # Check if the pet label is in the classifier label (for match) 
        if pet_label in classifier_label: 
           results_dic[filename].extend([classifier_label, 1])
        else: 
           results_dic[filename].extend([classifier_label, 0]) 