# 🚀 Affiliate Management System

## 📌 Overview

This is a full-stack Affiliate Management System built using Django and React.
It allows affiliates to promote products, track referrals, generate orders, and earn commissions.

---

## 🛠 Tech Stack

* Backend: Django, Django REST Framework
* Frontend: React.js
* Database: SQLite
* Visualization: Chart.js

---

## ⚙️ Setup Instructions

### 🔹 Backend Setup

```bash
cd affiliate_system
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

### 🔹 Frontend Setup

```bash
cd affiliate-frontend
npm install
npm start
```

---

## 🔥 Features

### ✅ Affiliate Management

* Affiliate profile creation
* Approval workflow (admin-controlled)
* Affiliate tracking via referral links

### ✅ Tracking & Attribution

* Unique referral links
* Click tracking
* Affiliate-based order attribution

### ✅ Order & Commission

* Order creation
* Automatic commission generation
* Commission status (Pending / Paid)
* Admin can mark commissions as paid

### ✅ Dashboard

* Total orders
* Total revenue
* Commission breakdown
* Charts for analytics

---

## 📊 API Endpoints

* `GET /api/dashboard/` → Dashboard data
* `POST /api/order/` → Create order
* `GET /api/visit/<product_id>/` → Track visit

---

## 🗂 Database Schema

User → AffiliateProfile
Affiliate → ReferralClick
Product → Order
Order → Commission

---

## 📬 Postman Collection

Postman collection is included for API testing.

---

## 🎬 Demo

(Add your demo video link or live deployment link here)

---

## 🚀 Future Improvements

* Coupon system
* Multi-tier commission
* Fraud detection
* Payout automation

---

## 🎯 Conclusion

This project demonstrates a complete affiliate lifecycle including tracking, attribution, commission calculation, and admin-controlled payout workflow.
