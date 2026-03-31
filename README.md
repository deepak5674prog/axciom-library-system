# Library Management System - Axciom Assignment

Assignment Submission for Axciom Consulting

## Overview
This project implements a Library Management System based on the given problem statement including system flow, modules, and validations.

## Features

### Login
- Admin and User login

### Maintenance (Admin Only)
- Add Membership (6 months / 1 year / 2 years)
- Add Book
- User Management

### Transactions
- Check Book Availability
- Issue Book (15-day return rule)
- Return Book
- Fine Payment (mandatory if applicable)

### Reports
- Books list
- Members list
- Issued books

## Validations Implemented
- Mandatory field checks
- Issue date cannot be before today
- Return date auto-set to 15 days
- Fine calculation for late return
- Fine must be paid before return completion

## Tech Stack
- Python (CLI-based system)

## Assumptions
- UI is simulated via CLI due to time constraints
- Author auto-fill is simulated using stored data

## How to Run
python main.py
