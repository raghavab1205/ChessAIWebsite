# Chess AI Website

This project is a web-based chess platform being developed to allow users to play chess against an AI opponent trained using a combination of **Deep Learning and Reinforcement Learning**.

The AI model is designed to imitate a **Magnus Carlsen–style approach to gameplay**. During training, the system uses the **Stockfish chess engine** to provide the chess environment, validate moves, and assist the learning process by suggesting the top candidate moves.

The web interface for interacting with the AI is currently **under development**.

---

# Project Objective

The goal of this project is to experiment with combining:

- Reinforcement Learning
- Deep Learning
- Classical chess engines

The AI learns by interacting with the chess environment while receiving guidance from Stockfish during training.

Instead of building a purely search-based chess engine, this project focuses on creating a **learning-based chess agent** and integrating it into a web application.

---

# AI Training Approach

The AI model was trained using a hybrid approach that combines reinforcement learning with deep learning.

## Reinforcement Learning

The model improves through repeated gameplay and interaction with the chess environment.

## Deep Learning

A neural network is used to approximate decision-making based on board positions.

## Stockfish Integration

Stockfish is used for several purposes:

- Chess environment simulation  
- Move validation  
- Game rule enforcement  
- Training assistance through **top 3 move suggestions**

The engine acts as a strong reference during training to guide the learning process.

---

# Training Constraints

Training reinforcement learning models for chess typically requires extremely large computational resources. This project was trained using personal hardware, which limited the scale of training.

Training setup:

GPU  
RTX 5050  

CPU  
AMD Ryzen 7 250U  

Training time  
Approximately **2 months**

Due to limited compute power and limited high-quality training data, the trained model currently has **low accuracy and weaker gameplay compared to professional chess engines**.

The focus of the project is experimentation with learning-based chess AI rather than achieving engine-level performance.

---

# Current Project Status

- AI model training completed
- Stockfish integration implemented for training
- Web interface under development
- Project not yet deployed

---

# Repository Purpose

This repository contains the code and components used for:

- AI training experiments
- Chess environment interaction
- Integration of the trained model into a web-based chess interface
