# K9 Weight Log

## Overview
The K9 Weight Log doctype tracks individual weight measurements for K9 units, allowing for monitoring of weight trends and health status.

## Fields

### Required Fields
- **k9_profile**: Link to K9 Profile
- **log_date**: Date of the weight measurement (default: Today)
- **weight_kg**: Weight in kilograms (2 decimal places)

### Optional Fields
- **body_condition_score**: Body condition score on 1-9 scale (1=Emaciated, 5=Ideal, 9=Obese)
- **notes**: Additional notes about the weight log entry
- **recorded_by**: User who recorded the weight (auto-populated)

### Calculated Fields (Read-only)
- **previous_weight_kg**: Previous weight recorded for this K9
- **weight_change_kg**: Difference from previous weight (current - previous)
- **weight_change_percent**: Percentage change from previous weight

## Features

### Automatic Calculations
- On save, the system fetches the most recent weight log for the K9
- Calculates weight change in kg and percentage
- Displays visual indicators for weight change (color-coded)

### Profile Updates
- On submit, updates the K9 Profile's `current_weight_kg` field
- Sets `weight_status` based on body condition score:
  - Underweight (score < 4)
  - Normal (score 4-6)
  - Overweight (score > 6)
  - Alert (change > 5%)

## Usage

1. Navigate to K9 Health workspace
2. Click "Weight Logs" shortcut
3. Click "New" to create a new weight log entry
4. Select the K9 Profile
5. Enter the weight and optionally the body condition score
6. Add notes if needed
7. Submit the record

## Notifications
When weight change exceeds 5%, a notification is triggered to the handler and veterinarian (US059).
