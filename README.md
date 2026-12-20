# Chatbot Assistant - Academic / Practice Project

> B.Tech final-year level practice project for learning NLP. Not a production support bot.

## Overview
A rule-and-intent based chatbot that answers common college/support questions, designed to practise text preprocessing, intent classification and response selection.

## Problem
Users ask repetitive questions (timings, fees, documents, password reset). A chatbot can answer instantly and escalate complex cases to a human.

## Features
- Intent detection for greetings, timings, fees, documents and support
- Keyword and TF-IDF based matching concepts
- Fallback response with escalation suggestion
- Chat interface concept with Flask backend
- Conversation logging for improving intents

## Tech stack
Python, NLTK/scikit-learn concepts, Flask, HTML/CSS/JavaScript

## Architecture
User message -> preprocessing (lowercase, tokenise, remove stop words) -> intent classifier -> response template -> chat UI. chatbot.py contains the starter intent logic.

## Setup
1. Clone the repository.
2. Run the starter: python chatbot.py
3. Type a question such as "what are college timings" and try variations.

## Future scope
- Train a TF-IDF + Logistic Regression intent model
- Connect to an LLM API for open-ended answers with guardrails
- WhatsApp/Telegram integration and analytics
