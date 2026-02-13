# Product Requirement Document (PRD) - User Management Module
**Project**: Koperasi Merah Putih - Digital Transformation
**Version**: 1.0 - Draft
**Date**: 2026-02-11

---

## 1. Executive Summary
Development of a robust **User Management System** to serve as the foundation of the "Digital Cooperative Identity". This module will manage member data, secure access, and facilitate the transition from traditional to digital-first cooperative operations.

## 2. Core Features (Minimum Viable Product)

### A. Authentication & Security
*   **Login System**:
    *   **Email & Password**: Standard secure login.
    *   **OAuth (Google)**: One-click login to increase accessibility for members less familiar with password management.
*   **Forgot Password**:
    *   Self-service password reset via unique, time-limited email links.

### B. Member Management (Admin Dashboard)
*   **Centralized Directory**:
    *   List view of all members with search/filter capabilities (Name, Member ID, Status).
*   **Status Management**:
    *   `Active`: Full access to cooperative services.
    *   `Inactive`: Restricted access (login blocked, transactions frozen).
    *   **Toggle Mechanism**: Simple UI switch for admins to update status.

### C. User Interface (Member Portal)
*   **Profile Status**: Visual indicator of account status (e.g., "Active Member" badge).

---

## 3. Strategic Enhancements (Roadmap)

To support the mission of empowering UMKM and cutting out middlemen, the following features are recommended for future phases:

### A. Digital Identity (E-KTA)
*   **QR Code Integration**: Each member gets a unique static QR code.
*   **Use Case**: Verification at physical touchpoints (collecting harvest, shopping at cooperative stores) without needing physical ID cards.

### B. Role-Based Segmentation
Differentiation of user roles to tailor features:
*   **Member**: Savings, Loans, Shopping.
*   **UMKM Partner**: Selling products, Supply chain integration.
*   **Administrator**: Management & Audit.

### C. Tiered Membership (Gamification)
*   Levels (Bronze, Silver, Gold) based on activity/savings.
*   Incentivizes active participation and loyal usage of cooperative services.

---

## 4. Technical Architecture Overview
*   **Backend**: Frappe Framework (Python).
*   **Frontend**: Frappe Desk / Custom Web Portal.
*   **Database**: MariaDB.
*   **Auth**: OAuth 2.0 Standard.
