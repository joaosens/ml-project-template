# Modular ML CLI – Training & Prediction System


## Overview

This project is a modular Machine Learning CLI application built in Python.

The goal is not only to train a model, but to structure the system in a clean and scalable way.

-- 

## It supports:

YAML-based configuration

Modular architecture

Model factory pattern

Structured logging (file + terminal)

Model persistence using joblib

Separate training and prediction commands

This project was built as an exercise in clean architecture for ML systems.

Project Structure
project/

![dirs](assets/dir.png)
![srcfiles](assets/srcfiles.PNG)

-- 

## How It Works


1. Configuration (YAML)

All model settings are defined in default.yaml.


### Example:
```yaml 
model:
  type: "hgb"
  params:
    random_state: 42

training:
  test_size: 0.2
  random_state: 42

data:
  path: "data.csv"
  target_column: "target"
```
This allows changing model type and parameters without modifying code.

2. Training Flow


### Command:

`python main.py train --config default.yaml --base_dir models --filename model.pkl`


### Flow:

Load and validate config

Load dataset using DataLoader

Create model using ModelFactory

Create split train-test using Trainer

Train model using Train

Save trained model using ModelPersistence

Log training results


3. Prediction Flow


### Command:

`python main.py predict --base_dir models --filename model.pkl --input data.csv --output submission.csv`


### Flow:

Load trained model

Load input CSV

Run model.predict()

Save predictions to CSV

Log execution

Architecture Design

-- 

## Each component has a single responsibility:

main.py → CLI entry point and global error handling

config.py → Configuration validation

config_log.py → Logging setup

data_loader.py → Dataset loading and X/y separation

model_factory.py → Model instantiation

trainer.py → Training logic and evaluation

model_persistence.py → Model saving and loading

predict.py → Inference execution

The goal was to separate concerns and avoid mixing responsibilities.

## Logging

Logs are:

Printed to terminal

Saved in /logs/ with timestamp

Format:

timestamp - level - module - message
Requirements


## Purpose of This Project

This project was built to practice:

Clean ML architecture

Modular design

CLI applications

Logging

Configuration validation

Error handling

It is not focused on model performance, but on system structure.


