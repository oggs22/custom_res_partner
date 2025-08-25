# Custom Res Partner Module

## 📌 Overview
The **custom_res_partner** module extends the core `res.partner` model to manage partner holiday and leave information.  
It introduces new fields, a daily automated action (cron job), and a wizard to efficiently update holiday dates for multiple partners.

---

## 🚀 Features

### 🔹 Extended Partner Model
Adds four custom fields to the `res.partner` model:

- **Holiday Date**: A date field to specify a partner's holiday.  
- **Leave Type**: A selection field with *"Full Day"* and *"Half Day"* options.  
- **Enable Holiday**: A boolean field to enable or disable the holiday date.  
- **Leave Hours**: A read-only numeric field that automatically calculates the number of hours based on the *Leave Type*:
  - Full Day → **8 hours**  
  - Half Day → **4 hours**  
  - Not set → **0 hours**

### 🔹 User Interface
- A new **tab** has been added to the contact form view to display the four new fields.  
- **Leave Hours**: This field is read-only and automatically computed.  
- **Leave Type** and **Enable Holiday**: These fields are read-only for users who are not part of the **Administrators** group.  


### 🔹 Security
- Access to the module is controlled by a security rule.  
- Only the **Administrators** group can insert or modify the *Leave Type* and *Enable Holiday* fields.  

### 🔹 Automated Actions
- A **daily cron job** runs automatically.  
  - For partners with **Enable Holiday** checked, the *Holiday Date* is set to **February 5, 2026**.  
  - For all other partners, the *Holiday Date* is cleared.  

### 🔹 Wizard
- A user-friendly wizard allows selecting a date and updating the *Holiday Date* for all partners (ignores *Enable Holiday*).  

---

## ⚙️ Installation

### Option 1: Manual Installation
1. Place the `custom_res_partner` folder inside your Odoo **addons path**.  
2. Log in to Odoo as an **administrator**.  
3. Go to **Apps**, click **Update Apps List**, and search for *Custom Res Partner*.  
4. Click **Install**.  

### Option 2: Using Docker
1. Clone this repository.  
2. Run the following command to start Odoo with Docker Compose:  
   ```bash
   docker compose up -d --build
3. Access Odoo from your browser (default: http://localhost:8069).

4. Log in as administrator and install the Custom Res Partner module.

5. You can now test and use the module inside the Docker environment.

---

## 🖥️ How to Use

### Manual Holiday Update (Wizard)

1. Open the wizard from the menu **Contacts → Settings → Update Holiday Date** or by clicking the **Update All Holidays** button inside the **Holiday Information** tab.  
2. Select the desired date from the calendar.  
3. Click **Update All** to apply the new holiday date to all partners.  

---

## 📋 Fields and Functionality

- Navigate to a **Contact** profile → New tab **Holiday Information**.  
- Toggle **Enable Holiday** to activate cron job for that partner.  
- Select **Leave Type** → *Leave Hours* updates automatically.  

---

## 🛠️ Technical Details
This module was developed for **Odoo 18** and follows best practices:

- ✅ Internationalization support (`.po` files) for **Italian**.  
- ✅ `__manifest__.py` includes dependencies and data files.  

---

## 📄 License
This module is licensed under the **LGPL-3.0 (Lesser General Public License v3)**.  
You are free to use, modify, and distribute it under the terms of the LGPL-3.0 license.  
For more details, see the [GNU LGPL v3.0](https://www.gnu.org/licenses/lgpl-3.0.html).  

