#!/usr/bin/env bash

# Backend
cd backend || exit 1
pip install -r requirements.txt
uvicorn main:app --reload &

# Frontend
cd ../frontend || exit 1
npm install
npm run dev
