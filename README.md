# 🔒 Password Strength Checker 🔑

[![Python Badge](https://img.shields.io/badge/Language-Python-blue)](https://www.python.org/) [![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

A simple, command-line Python utility to analyze the strength of a given password based on length, character complexity, and variety. This tool is designed to provide immediate feedback on how to improve password security.

---

## ✨ Features

* **Scoring System:** Rates the password on a scale of 0 to 5.
* **Detailed Feedback:** Provides specific suggestions if the password is weak.
* **Simple Loop:** Allows checking multiple passwords without restarting the script.
* **CIA Triad Focus:** Directly addresses the **Confidentiality** aspect of security by promoting strong authentication.

---

## 🧠 What I Learned from This Project

This project provided hands-on experience in critical security and programming concepts:

* **Secure Authentication:** Learned the core principles of **input validation** and secure **authentication enforcement**, defining minimum requirements for password complexity (length, character sets).
* **Logical Control Flow:** Practiced using **Boolean flags** and structured conditional logic (`if/elif/else`) to check multiple criteria simultaneously, a common practice in security scripts.
* **Defensive Programming:** Implemented feedback mechanisms to guide users toward stronger passwords, demonstrating an understanding of user-focused security design.

---

## 🚀 Getting Started

### Prerequisites

You only need **Python 3** installed on your system.

### Usage

1.  Save the code as `password_checker.py`.
2.  Run the script directly from your terminal:

    ```bash
    python password_checker.py
    ```

---

## ⚖️ Scoring Logic

The password receives 1 point for meeting each of the following criteria, for a maximum score of 5:

| Criteria | Score Contribution |
| :--- | :--- |
| Length $\ge 8$ characters | +1 |
| Includes lowercase letters | +1 |
| Includes uppercase letters | +1 |
| Includes digits | +1 |
| Includes special characters | +1 |

| Score | Rating |
| :--- | :--- |
| **5** | **excellent** |
| **4** | **strong** |
| **2** | **medium** |
| **0-1 or 3** | **weak** |

---

## 💡 Areas for Improvement (Future Work)

* **Better Rating Logic:** The current rating logic is slightly inconsistent (e.g., skips score 3). This should be corrected for more accurate ratings.
* **Entropy Calculation:** Implement a mathematical **entropy calculation** (Shannon Entropy) for a more robust measure of randomness.
* **Common Passwords:** Integrate a simple check against a small list of banned or common passwords.