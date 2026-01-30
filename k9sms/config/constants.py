# -*- coding: utf-8 -*-
# K9SMS Configuration Constants


# Weight-related thresholds
WEIGHT_ALERT_KG = 2  # kg variation that triggers alert
WEIGHT_CHANGE_PERCENT_ALERT = 10  # percent change that triggers alert
WEIGHT_CHANGE_PERCENT_MODERATE = 5  # percent change for moderate alert

# Certification expiry thresholds
CERTIFICATION_EXPIRY_WARNING_DAYS = 30  # days before expiry to show warning
CERTIFICATION_EXPIRY_CRITICAL_DAYS = 7  # days before expiry to show critical

# Vaccination reminder
VACCINATION_REMINDER_DAYS = 7  # days before vaccination to send reminder

# Weight trend analysis
WEIGHT_TREND_MIN_LOGS = 3  # minimum number of logs required for trend analysis
WEIGHT_TREND_DAYS = 7  # number of days to analyze for weight trends

# Training compliance
TRAINING_COMPLIANCE_DAYS = 30  # number of days to look back for compliance reporting

# Body condition scoring
BCS_UNDERWEIGHT_THRESHOLD = 4
BCS_OVERWEIGHT_THRESHOLD = 6
