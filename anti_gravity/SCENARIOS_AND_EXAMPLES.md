# 🏥 Scenarios & Field Examples for Disease Risk Prediction

This document provides a breakdown of what the input fields represent and gives you 3 COMPLETE example sets to try in the "Patient Assessment" form.

---

## � Medical Reference Ranges (Cheat Sheet)

Use this table to understand what "Normal", "High", and "Low" values look like for the input fields.

| Field Name | Unit | **Normal Range** ✅ | **Abnormal / High** ⚠️ | What it indicates |
|------------|------|-------------------|----------------------|-------------------|
| **Patient Age** | Years | N/A | N/A | Risk factor for different diseases (e.g. Alzheimer's > 65). |
| **Blood cell count** | million/mcL | **4.3 - 5.8** | < 4.0 or > 6.0 | General health status; anemia or polycythemia. |
| **White Blood cell** | thousand/mcL | **4.5 - 11.0** | > 11.0 | **Infection**, inflammation, or immune response. |
| **Respiratory Rate** | breaths/min | **12 - 20** | > 25 | Respiratory distress; common in mitochondrial issues. |
| **Heart Rate** | beats/min | **60 - 100** | > 100 | Tachycardia; stress on the body. |
| **Test 1 - 5** | (Arbitrary) | **0.0 - 0.2** | > 0.5 | Specific biomarkers (e.g. lactate levels). |

---

## 🧪 3 Complete Testing Scenarios

Copy-paste these values into the "Patient Assessment" form to verify model behavior.

### Scenario 1: The "Healthy" Baseline (Control)
*A standard adult with all stats within the normal green zone.*

| Field | Value | Notes |
|-------|-------|-------|
| **Patient Age** | `30` | Young Adult |
| **Blood cell count** | `4.8` | ✅ Perfect middle of normal |
| **White Blood cell** | `7.0` | ✅ Normal |
| **Respiratory Rate** | `16` | ✅ Normal |
| **Heart Rate** | `72` | ✅ Normal Resting |
| **Test 1 - 5** | `0.0` | No elevated markers |
| **Genetics** | `No` | No family history |

---

### Scenario 2: High Risk - "Mitochondrial Pattern" ⚠️
*A child showing signs of distress and infection.*

| Field | Value | Notes |
|-------|-------|-------|
| **Patient Age** | `8` | Pediatric case |
| **Blood cell count** | `5.2` | Normal |
| **White Blood cell** | **14.5** | ⚠️ **High** (Possible infection/inflammation) |
| **Respiratory Rate** | **32** | ⚠️ **High** (Respiratory distress) |
| **Heart Rate** | **115** | ⚠️ **High** (Tachycardia) |
| **Test 1** | **0.9** | ⚠️ Elevated biomarker |
| **Genes: Mother** | `Yes` | Maternal inheritance pattern |
| **Birth Asphyxia** | `Yes` | History of oxygen deprivation |

---

### Scenario 3: Senior Case - "Alzheimer's Warning" 🧠
*An elderly patient with family history and subtle blood changes.*

| Field | Value | Notes |
|-------|-------|-------|
| **Patient Age** | **78** | ⚠️ Senior (High risk) |
| **Blood cell count** | `4.1` | Slightly Low (Anemia common in elders) |
| **White Blood cell** | `6.0` | Normal |
| **Respiratory Rate** | `18` | Normal |
| **Heart Rate** | `65` | Normal |
| **Test 5** | **0.7** | ⚠️ Elevated specific marker |
| **Inherited: Father**| `Yes` | Paternal family history |
| **Symptom 1** | `1.0` | Presence of confusion/memory loss |

---

## 📥 Need more data?
You can download the **Batch Sample Files** from the "Batch Analysis" tab in the app, which contains 20+ rows of these patterns mixed together!
